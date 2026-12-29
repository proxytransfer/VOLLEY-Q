# VOLLEY-Q

VOLLEY-Q is an open engineering project for volleyball video analysis, with priority on:

1. individual player detection, tracking and identity persistence;
2. court position, rotation order and positional fault analysis;
3. individual attack, defense, serve, block and reception events;
4. tactical and team-level analysis;
5. individual and team performance evaluation.

Predictive analytics is optional and deliberately deferred until the descriptive, event and performance pipeline is validated.

## Current status

- REV 0.1: repository baseline, video-ingest audit and test protocol.
- A 71-second broadcast recording was supplied for initial media QA.
- The supplied recording is not committed because it is a 146 MB broadcast asset. Keep it locally under `tests/fixtures/` or use private storage; do not publish copyrighted match footage.
- The current audit script checks decoding, metadata and likely camera cuts. It is **not** a player/ball tracker.
- Open-source candidates and their constraints are assessed in [the algorithm selection report](docs/ALGORITHM_SELECTION_REV_0_1.md).

## Run the initial video audit

```bash
python -m pip install -r requirements.txt
python scripts/audit_video.py /path/to/match.mp4 --out artifacts/video-audit
```

Outputs:
- `video-audit.json`: metadata, SHA-256 and sampled scene-change timestamps.
- `contact-sheet.jpg`: sampled frames for visual inspection.

See [the test protocol](docs/TEST_PROTOCOL.md), [the REV 0.1 report](docs/TEST_REPORT_REV_0_1.md), and [fixture policy](tests/fixtures/README.md).
