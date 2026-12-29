# Test report — REV 0.1

**Status:** media ingest and visual sampling passed; player tracking not yet executed.

## Input fingerprint
- Original filename: `Screenrecorder-2026-12-29-00-57-38-583.mp4`
- Size: 145,955,587 bytes
- SHA-256: `8201d99409ebf59b7e7cc385e3cfcacc8e7de051b0b630c0d3212ea0e26565aa`
- Decode: OpenCV successfully decoded the complete stream
- Duration: 71.024 seconds
- Resolution: 2400 × 1080
- Frame rate: 24.1045 FPS
- Frames: 1,712
- Samples: 36 at 2-second intervals

## Results
- Full-file decode: **PASS**
- Metadata extraction: **PASS**
- Sample contact sheet: **PASS**
- Shot-change candidates: **16**
- Dark sampled frames: **0**
- Player detection/tracking: **NOT RUN**
- Jersey OCR / identity persistence: **NOT RUN**
- Ball tracking / event attribution: **NOT RUN**

## Candidate shot changes
These are histogram-based candidates, not ground-truth camera-cut labels:
- 1.991s — distance 0.5361
- 9.957s — distance 0.5081
- 11.948s — distance 0.6989
- 13.939s — distance 0.6002
- 29.870s — distance 0.5610
- 31.861s — distance 0.6191
- 35.844s — distance 0.7357
- 43.809s — distance 0.8617
- 45.801s — distance 0.9159
- 47.792s — distance 0.8333
- 55.757s — distance 0.5892
- 57.748s — distance 0.4445
- 59.740s — distance 0.7361
- 61.731s — distance 0.7513
- 63.722s — distance 0.7720
- 65.714s — distance 0.5586

## Environment limitation
The execution environment has OpenCV, PyTorch CPU and Tesseract, but does not have Ultralytics, ONNX Runtime, Supervision, EasyOCR, or cached pretrained detection weights. Therefore a real YOLO + ByteTrack inference could not be executed in this run. No synthetic tracking result is reported.

## Assessment
This is a useful **broadcast robustness sample** because it contains wide court views, close-ups, scoreboard overlays and camera changes. It is not sufficient as the sole benchmark for continuous six-player tracking: the camera frequently removes the full court from view.

Next test should run a pretrained volleyball-capable detector/tracker on wide-view intervals and separately evaluate identity recovery across camera cuts. A fixed, elevated full-court recording is also required for court calibration and reliable positional-error analysis.
