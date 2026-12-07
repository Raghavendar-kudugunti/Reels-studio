# QA: docker_v02.mp4

1080x1920 @ 30.000 fps, 59.60 s, audio: True

| level | check | detail |
|---|---|---|
| PASS | render vs plan | 1080x1920, 30 fps, 59.6 s |
| PASS | frame 0 | mean 197.3, contrast 61.0; still confirm it's a finished composition |
| PASS | hook text | '“It works on my machine.”' at 0.1 s: ~100.0 px font, largest of 2 lines (>= 84), contrast 12.5:1 (>= 7:1) |
| PASS | single-frame flashes | none |
| WARN | pops | small spikes at [13.533, 46.533, 57.233]: intended hits, or glitches/stray transitions? |
| PASS | cuts vs plan | max error 0.6 f; missing []; unplanned [5.967, 6.0, 6.033, 6.1, 10.867, 10.9, 10.933, 10.967, 15.3, 16.9, 16.933, 24.367, 25.0, 25.033, 25.067, 34.133, 34.167, 34.2, 34.233, 34.267, 34.3, 36.967, 37.167, 37.2, 37.233, 37.267, 38.767, 51.733, 51.767, 51.8] |
| PASS | loudness | -14.4 LUFS (target -14.0 +/-1), true peak -1.4 dBTP (<= -1.0) |
| INFO | loudest moment | loudest 100 ms at 22.5 s (-5.8 dBFS); voice clock: confirm the payoff hit is the loudest non-voice sound and sits in a VO pause |
| PASS | silence before peak | silences >= 0.4 s below -30.0 dBFS: [{'from': 20.2, 'to': 20.65}, {'from': 23.7, 'to': 24.4}, {'from': 31.05, 'to': 31.55}] |

Sheets: qa_v02\beats_sheet.jpg, qa_v02\phone_sheet.jpg, qa_v02\hook_sheet.jpg
Look at all three: numbers catch broken, not bad. The hook sheet is the muted test.
