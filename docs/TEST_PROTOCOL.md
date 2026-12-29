# VOLLEY-Q — Test protocol REV 0.1

## Scope
The first test separates media-ingest quality from actual volleyball understanding. A successful decode is not evidence of successful tracking.

## Supplied sample
- Duration: approximately 71.0 s
- Resolution: 2400 × 1080
- Frame rate: approximately 24.10 FPS
- Size: approximately 146 MB
- Content: televised indoor volleyball with wide court views, player close-ups, scoreboard overlays and camera changes.

## REV 0.1 checks
1. Decode the complete video.
2. Record FPS, frame count, dimensions, duration, file size and SHA-256.
3. Sample frames at a fixed interval.
4. Estimate abrupt camera/scene changes using HSV histogram distance.
5. Produce a contact sheet and machine-readable JSON report.

## Known limitations of this sample
- It is a broadcast edit, not a continuous fixed-camera recording.
- Close-ups remove part or all of the court and several players from view.
- Camera cuts interrupt visual tracks; a tracker ID cannot be assumed to represent the same athlete after a cut.
- Scoreboard graphics and overlays can interfere with generic object detectors.
- A single broadcast angle may not expose all six players or all court lines.

## Next acceptance tests
| Capability | Evidence required |
|---|---|
| Player detection | Bounding boxes on wide-view frames; precision/recall review |
| Short-term tracking | Stable track IDs through rallies and ordinary occlusion |
| Cross-cut identity | Re-identification validated separately; no assumed continuity |
| Jersey identity | OCR plus temporal consensus, manually verified |
| Court mapping | Calibrated court-line intersections and reprojection error |
| Ball tracking | Trajectory continuity and contact-time error |
| Event attribution | Attack/defense/serve assigned to the correct athlete |
| Tactical metrics | Independently checked against manually tagged rallies |

## Important distinction
The supplied video can be used for a robustness/ingest test. For reliable six-player tracking and court-position measurement, the next benchmark should also include a continuous, elevated, fixed-camera recording showing the entire court. The broadcast sample remains useful as a separate multi-camera stress test.
