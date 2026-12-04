import Foundation
import PDFKit
// usage: pdftext <in.pdf> <out.json>  -> [{"pagina": n, "text": "..."}]
let a = CommandLine.arguments
guard a.count == 3, let doc = PDFDocument(url: URL(fileURLWithPath: a[1])) else { print("cannot open"); exit(1) }
var pages: [[String: Any]] = []
for i in 0..<doc.pageCount { pages.append(["pagina": i + 1, "text": doc.page(at: i)?.string ?? ""]) }
let d = try! JSONSerialization.data(withJSONObject: pages, options: [])
try! d.write(to: URL(fileURLWithPath: a[2]))
print(a[1].split(separator: "/").last!, doc.pageCount, "pages")
