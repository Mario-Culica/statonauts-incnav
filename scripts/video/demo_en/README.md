# English demo video (pre-recorded, 1:35)

`media/video/Statonauts_demo_EN.mp4` with burned-in English subtitles and barely audible background music (no voice),
plus `media/video/Statonauts_demo_EN.srt`. It plays on slide 15 of the 10-minute pitch (`deck/pitch-10min`); a click on a screen, or D, still opens the app live.

A fast tour of what the app does, a few seconds per screen: the live check of Eurostat from the browser, the 3D map's
guided tour in dark mode, the AI assistant comparing two counties, the Lab simulator, the scenario studio, the
comparator, the Explorer, the daily observatory, the full analysis, the mayor's one-page brief in English and
Ukrainian, the coding sheet, the evidence library and the in-browser reproduction. It ends on the reproduction
result (all checks passed), which leads into slide 16.

Music: composed algorithmically by `muzica_demo.py` (numpy only, no third-party material), mixed quietly (about -44 dBFS RMS). The opening Live scene (Eurostat and data.gov.ro queried from the browser) was recorded on 8 Dec 2026; every other scene was recorded from the running app on 9 Dec 2026, after the adjudication (Romania 47.2).

Rebuild on a Mac with Google Chrome, with the local server running on port 8770 (`python3 validare/server.py`):

```
python3 scripts/video/demo_en/rec.py /tmp/demo_out
python3 scripts/video/demo_en/muzica_demo.py 93 /tmp/demo_out/music.wav
swift scripts/video/demo_en/enc.swift /tmp/demo_out media/video/Statonauts_demo_EN.mp4 /tmp/demo_out/music.wav
```

`rec.py` drives headless Chrome over the DevTools protocol (standard library only) and records screencast frames (and writes `demo.srt` next to them);
`enc.swift` assembles them with the music into H.264/AAC using AVFoundation. The text is in `scene_en.py`.
