# Open-source algorithm assessment — REV 0.1

Assessment date: 2026-12-29.

This is a source-code and published-documentation review. It is not a benchmark run of these projects on the supplied video.

## Candidate matrix

| Project | Reusable capability | Constraint for VOLLEY-Q | Decision |
|---|---|---|---|
| [Volleystat](https://github.com/SettNozz/volleystat) | Broad fixed-camera pipeline: YOLO11m-pose + ByteTrack, ball trajectory, court calibration, rally/contact events and analytics | Explicitly targets 4K fixed-camera footage; requires local model weights/MLflow. Repository metadata does not declare a license, so do not copy or redistribute code until licensing is clarified. | First source-code review candidate for a fixed-camera benchmark; not selected for the supplied broadcast video |
| [RAVEL-VB](https://github.com/asigatchov/RAVEL-VB-beachvolleyball-tracking) | Temporal player association, ball/head detection, JSON predictions, annotated video; PyTorch and OpenVINO CPU paths | Published evaluation is on beach-volleyball footage. Indoor six-player transfer is unverified. Reported player mAP50:95 for RAVEL-VB-002 is 0.5094 on its beach test. | Experimental detector/tracker baseline; MIT license |
| [Fast Volleyball Tracking Inference](https://github.com/asigatchov/fast-volleyball-tracking-inference) | Mature ball trajectory/rally extraction; court-aware contact calculator can consume player detections | Main documented pipeline is ball tracking and rally extraction, not a complete persistent six-player identity engine. Treat player detections as an upstream dependency. | Reuse later for ball/rally processing, not as the main player tracker |
| [Volleyball-Metrics](https://github.com/kairsato/Volleyball-Metrics) | Integrated desktop pipeline: player detection, custom multi-tracker/ReID, court calibration, ball and action detection, stats | Author explicitly reports that player identification and game-state accuracy are not yet reliable enough to recommend. AGPL-3.0 obligations must be considered before code integration. | Inspect selectively; do not adopt as production core without a local benchmark |

## Implications for the supplied video

The supplied 71-second sample is a broadcast recording with camera cuts, close-ups and wide views. It is suitable for:
- ingest and decode validation;
- shot-change detection;
- stress testing detections under changing scale, viewpoint and partial visibility;
- testing whether a tracker correctly terminates tracks at camera cuts instead of inventing identity continuity.

It is not suitable as the only calibration benchmark for:
- continuous six-player trajectories;
- full-court homography;
- positional fault and rotation-order analysis;
- complete defensive formation reconstruction.

Those tasks require a continuous elevated fixed-camera recording with all court boundaries visible.

## Architecture decision

Do not treat ByteTrack as an end-to-end volleyball algorithm. It is a detection-association tracker. VOLLEY-Q still needs:
1. a volleyball-capable player detector;
2. short-term multi-object tracking;
3. player re-identification across occlusion/camera changes, with explicit confidence;
4. jersey-number OCR with temporal voting and manual correction;
5. court calibration and player-to-court coordinate mapping;
6. volleyball event recognition and player attribution.

No source project is copied into VOLLEY-Q at this stage. The next integration decision must follow a reproducible test on the same local video and a separate fixed-camera sample, plus license review.
