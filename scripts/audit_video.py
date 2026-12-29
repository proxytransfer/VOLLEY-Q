#!/usr/bin/env python3
"""Audit volleyball video suitability and extract reproducible sampling metadata.

This is a media-ingest QA tool, not a player detector or tracker.
Requires: opencv-python, numpy.
"""
from __future__ import annotations
import argparse, json, hashlib
from pathlib import Path
import cv2
import numpy as np

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video", type=Path)
    ap.add_argument("--out", type=Path, default=Path("artifacts/video-audit"))
    ap.add_argument("--sample-seconds", type=float, default=2.0)
    ap.add_argument("--cut-threshold", type=float, default=0.42,
                    help="Normalized HSV histogram distance threshold.")
    args = ap.parse_args()
    src = args.video.resolve()
    if not src.is_file():
        raise SystemExit(f"Video not found: {src}")
    args.out.mkdir(parents=True, exist_ok=True)
    cap = cv2.VideoCapture(str(src))
    if not cap.isOpened():
        raise SystemExit("OpenCV could not decode the input video.")
    fps = float(cap.get(cv2.CAP_PROP_FPS) or 0)
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)
    duration = total / fps if fps else 0
    step = max(1, int(round(fps * args.sample_seconds))) if fps else 1
    prev_hist = None
    cuts, samples = [], []
    dark_frames, frame_idx = 0, 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        if frame_idx % step == 0:
            hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            hist = cv2.calcHist([hsv], [0, 1], None, [32, 32], [0, 180, 0, 256])
            cv2.normalize(hist, hist)
            if prev_hist is not None:
                dist = float(cv2.compareHist(prev_hist, hist, cv2.HISTCMP_BHATTACHARYYA))
                if dist >= args.cut_threshold:
                    cuts.append({"time_seconds": round(frame_idx / fps, 3),
                                 "histogram_distance": round(dist, 4)})
            prev_hist = hist
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            if float(gray.mean()) < 12:
                dark_frames += 1
            thumb = frame.copy()
            cv2.putText(thumb, f"{frame_idx / fps:.1f}s", (18, 38),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 255), 2)
            samples.append((frame_idx / fps, thumb))
        frame_idx += 1
    cap.release()

    tiles = []
    for timestamp, frame in samples:
        h, w = frame.shape[:2]
        scale = min(640 / w, 360 / h)
        frame = cv2.resize(frame, (int(w * scale), int(h * scale)))
        tile = np.zeros((390, 640, 3), dtype=np.uint8)
        y, x = (360 - frame.shape[0]) // 2, (640 - frame.shape[1]) // 2
        tile[30 + y:30 + y + frame.shape[0], x:x + frame.shape[1]] = frame
        cv2.putText(tile, f"{timestamp:.1f}s", (12, 22),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.65, (255, 255, 255), 1)
        tiles.append(tile)
    if tiles:
        cols = 3
        rows = (len(tiles) + cols - 1) // cols
        sheet = np.zeros((rows * 390, cols * 640, 3), dtype=np.uint8)
        for i, tile in enumerate(tiles):
            sheet[(i // cols) * 390:(i // cols + 1) * 390,
                  (i % cols) * 640:(i % cols + 1) * 640] = tile
        cv2.imwrite(str(args.out / "contact-sheet.jpg"), sheet,
                    [cv2.IMWRITE_JPEG_QUALITY, 88])

    report = {
        "input_name": src.name, "size_bytes": src.stat().st_size,
        "sha256": sha256(src), "container_decode": "opencv",
        "fps": round(fps, 4), "frame_count": total,
        "width": width, "height": height, "duration_seconds": round(duration, 3),
        "sample_interval_seconds": args.sample_seconds,
        "sampled_frames": len(samples), "detected_scene_changes": cuts,
        "dark_sample_count": dark_frames,
        "limitations": [
            "This audit detects media properties and likely shot changes only.",
            "It does not detect, identify, or track players or the ball.",
            "Broadcast camera cuts and close-ups can break persistent player identity.",
            "Player-level statistics require a validated detector, tracker, re-identification and event attribution."
        ]
    }
    (args.out / "video-audit.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
