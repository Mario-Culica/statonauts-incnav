# English demo video (pre-recorded, 1:38)

`media/video/Statonauts_demo_EN.mp4` with burned-in English subtitles and barely audible background music (no voice),
plus `media/video/Statonauts_demo_EN.srt`. It plays on slide 17 of `deck/pitch-scurt-final` (press →).

A fast tour of what the app does, a few seconds per screen: the 3D map, key figures, the AI assistant comparing two
counties, the Lab simulator, the scenario studio, the comparator, the Explorer, the daily observatory, the full analysis,
information and privacy, the mayor's one-page brief in English and Ukrainian, the coding sheet, the evidence library,
the in-browser reproduction, and the three languages with light and dark themes.

Music: composed algorithmically by `muzica_demo.py` (numpy only, no third-party material), mixed quietly (about -44 dBFS RMS). Every figure was read from the running app on 8 Dec 2026.

Rebuild on a Mac with Google Chrome, with the local server running on port 8770 (`python3 validare/server.py`):

```
python3 scripts/video/demo_en/rec.py /tmp/demo_out
python3 scripts/video/demo_en/muzica_demo.py 98 /tmp/demo_out/music.wav
swift scripts/video/demo_en/enc.swift /tmp/demo_out media/video/Statonauts_demo_EN.mp4 /tmp/demo_out/music.wav
```

`rec.py` drives headless Chrome over the DevTools protocol (standard library only) and records screencast frames (and writes `demo.srt` next to them);
`enc.swift` assembles them with the music into H.264/AAC using AVFoundation. The text is in `scene_en.py`.
