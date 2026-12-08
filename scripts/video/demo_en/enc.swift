// Assemble timeline.json (screencast JPEG frames + narration clips) into an H.264/AAC MP4.
// Usage: swift enc.swift <dir-with-timeline.json> <out.mp4> [music.wav]  (with music.wav: music only, no narration)
import AVFoundation
import AppKit
import CoreImage

let args = CommandLine.arguments
let dir = URL(fileURLWithPath: args[1]); let outURL = URL(fileURLWithPath: args[2])
struct Frame: Decodable { let f: String; let t: Double }
struct Clip: Decodable { let wav: String; let t: Double; let dur: Double }
struct TL: Decodable { let w: Int; let h: Int; let end: Double; let frames: [Frame]; let clips: [Clip] }
let tl = try JSONDecoder().decode(TL.self, from: Data(contentsOf: dir.appendingPathComponent("timeline.json")))
let fps: Int32 = 25
let silent = dir.appendingPathComponent("silent.mp4")
try? FileManager.default.removeItem(at: silent)

// 1) frames -> silent video
let writer = try AVAssetWriter(outputURL: silent, fileType: .mp4)
let input = AVAssetWriterInput(mediaType: .video, outputSettings: [
    AVVideoCodecKey: AVVideoCodecType.h264, AVVideoWidthKey: tl.w, AVVideoHeightKey: tl.h,
    AVVideoCompressionPropertiesKey: [AVVideoAverageBitRateKey: 1_500_000, AVVideoProfileLevelKey: AVVideoProfileLevelH264HighAutoLevel]])
let adaptor = AVAssetWriterInputPixelBufferAdaptor(assetWriterInput: input, sourcePixelBufferAttributes: [
    kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32BGRA, kCVPixelBufferWidthKey as String: tl.w, kCVPixelBufferHeightKey as String: tl.h])
writer.add(input); writer.startWriting(); writer.startSession(atSourceTime: .zero)
let ctx = CIContext()
func buffer(for name: String) -> CVPixelBuffer? {
    guard let img = CIImage(contentsOf: dir.appendingPathComponent("frames").appendingPathComponent(name)) else { return nil }
    var pb: CVPixelBuffer?
    CVPixelBufferPoolCreatePixelBuffer(nil, adaptor.pixelBufferPool!, &pb)
    guard let p = pb else { return nil }
    let sx = CGFloat(tl.w) / img.extent.width, sy = CGFloat(tl.h) / img.extent.height
    ctx.render(img.transformed(by: CGAffineTransform(scaleX: sx, y: sy)), to: p)
    return p
}
let total = Int(ceil(tl.end * Double(fps)))
var fi = -1; var cur: CVPixelBuffer? = nil
for i in 0..<total {
    let t = Double(i) / Double(fps)
    var ni = fi
    while ni + 1 < tl.frames.count && tl.frames[ni + 1].t <= t { ni += 1 }
    if ni != fi || cur == nil { if let b = buffer(for: tl.frames[max(ni, 0)].f) { cur = b }; fi = ni }
    while !input.isReadyForMoreMediaData { usleep(2000) }
    adaptor.append(cur!, withPresentationTime: CMTime(value: CMTimeValue(i), timescale: fps))
}
input.markAsFinished()
let sem = DispatchSemaphore(value: 0)
writer.finishWriting { sem.signal() }; sem.wait()

// 2) silent video + narration clips -> final mp4
let comp = AVMutableComposition()
let vAsset = AVURLAsset(url: silent)
let vTrack = try await vAsset.loadTracks(withMediaType: .video)[0]
let vDur = try await vAsset.load(.duration)
let cv = comp.addMutableTrack(withMediaType: .video, preferredTrackID: kCMPersistentTrackID_Invalid)!
try cv.insertTimeRange(CMTimeRange(start: .zero, duration: vDur), of: vTrack, at: .zero)
let ca = comp.addMutableTrack(withMediaType: .audio, preferredTrackID: kCMPersistentTrackID_Invalid)!
var lastEnd = CMTime.zero
if args.count > 3 {  // background music only, no narration
    let m = AVURLAsset(url: URL(fileURLWithPath: args[3]))
    let mt = try await m.loadTracks(withMediaType: .audio)[0]
    let md = try await m.load(.duration)
    try ca.insertTimeRange(CMTimeRange(start: .zero, duration: min(md, vDur)), of: mt, at: .zero)
}
for c in (args.count > 3 ? [] : tl.clips) {
    let a = AVURLAsset(url: URL(fileURLWithPath: c.wav))
    let at = try await a.loadTracks(withMediaType: .audio)[0]
    let d = try await a.load(.duration)
    var start = CMTime(seconds: c.t + 0.15, preferredTimescale: 600)
    if start < lastEnd { start = lastEnd }
    try ca.insertTimeRange(CMTimeRange(start: .zero, duration: d), of: at, at: start)
    lastEnd = start + d
}
try? FileManager.default.removeItem(at: outURL)
let ex = AVAssetExportSession(asset: comp, presetName: AVAssetExportPreset1280x720)!
try await ex.export(to: outURL, as: .mp4)
print("written", outURL.path, CMTimeGetSeconds(vDur), "s")
