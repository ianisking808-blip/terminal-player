#!/usr/bin/env python3
"""Full-colour terminal video player for macOS."""

import argparse
import os
import shutil
import subprocess
import sys
import time
import struct
import tempfile

import cv2
import numpy as np


def parse_args():
    parser = argparse.ArgumentParser(
        description="Play a video as full-colour block art in Terminal."
    )
    parser.add_argument("video", help="Path to an input video")
    parser.add_argument("audio", nargs="?", help="Optional audio file (macOS afplay)")
    parser.add_argument(
        "--aspect", choices=("16:9", "original"), default="16:9",
        help="Display aspect mode (default: 16:9)"
    )
    parser.add_argument(
        "--width", type=int, default=0,
        help="Maximum output columns; 0 uses the full Terminal width"
    )
    parser.add_argument(
        "--fps", type=float, default=0,
        help="Maximum playback FPS; 0 uses the video's reported FPS"
    )
    return parser.parse_args()


def crop_to_aspect(frame, aspect):
    height, width = frame.shape[:2]
    if width / height > aspect:
        new_width = int(height * aspect)
        left = (width - new_width) // 2
        return frame[:, left:left + new_width]

    new_height = int(width / aspect)
    top = (height - new_height) // 2
    return frame[top:top + new_height, :]


def render_frame(frame, width, pixel_height):
    """Render two RGB pixels per terminal cell with a Unicode half-block."""
    source_h, source_w = frame.shape[:2]
    out_w = max(1, width)
    out_h = max(2, pixel_height)
    if out_h % 2:
        out_h -= 1

    scale = min(out_w / source_w, out_h / source_h)
    new_w = max(1, int(source_w * scale))
    new_h = max(2, int(source_h * scale))
    if new_h % 2:
        new_h -= 1

    resized = cv2.resize(frame, (new_w, new_h), interpolation=cv2.INTER_AREA)
    rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)

    canvas = np.zeros((out_h, out_w, 3), dtype=np.uint8)
    x0 = (out_w - new_w) // 2
    y0 = (out_h - new_h) // 2
    canvas[y0:y0 + new_h, x0:x0 + new_w] = rgb

    top = canvas[0::2].astype(np.uint8)
    bottom = canvas[1::2].astype(np.uint8)

    lines = []
    for upper, lower in zip(top, bottom):
        pieces = []
        last_fg = None
        last_bg = None
        for (r1, g1, b1), (r2, g2, b2) in zip(upper, lower):
            fg = (int(r1), int(g1), int(b1))
            bg = (int(r2), int(g2), int(b2))
            if fg != last_fg:
                pieces.append(f"\033[38;2;{fg[0]};{fg[1]};{fg[2]}m")
                last_fg = fg
            if bg != last_bg:
                pieces.append(f"\033[48;2;{bg[0]};{bg[1]};{bg[2]}m")
                last_bg = bg
            pieces.append("▀")
        pieces.append("\033[0m")
        lines.append("".join(pieces))

    return "\n".join(lines)


def format_time(seconds):
    seconds = max(0, int(seconds))
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    if hours:
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    return f"{minutes:02d}:{seconds:02d}"


def main():
    args = parse_args()
    video_path = os.path.expanduser(args.video)
    audio_path = os.path.expanduser(args.audio) if args.audio else None

    if args.width < 0 or args.fps < 0:
        print("Error: --width and --fps cannot be negative.", file=sys.stderr)
        return 2

    capture = cv2.VideoCapture(video_path)
    if not capture.isOpened():
        print(f"Error: cannot open video: {video_path}", file=sys.stderr)
        return 1

    if audio_path and not os.path.isfile(audio_path):
        capture.release()
        print(f"Error: audio file not found: {audio_path}", file=sys.stderr)
        return 1
    if audio_path and sys.platform != "darwin":
        capture.release()
        print("Error: audio playback currently uses macOS afplay.", file=sys.stderr)
        return 1

    source_fps = capture.get(cv2.CAP_PROP_FPS)
    if not source_fps or source_fps <= 0:
        source_fps = 30.0
    playback_fps = args.fps if args.fps > 0 else source_fps
    frame_delay = 1.0 / playback_fps

    terminal = shutil.get_terminal_size((120, 40))
    output_width = max(1, terminal.columns - 1)
    if args.width:
        output_width = min(output_width, args.width)
    output_height = max(2, (terminal.lines - 1) * 2)
    output_height -= output_height % 2

    frame_total = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
    cache = tempfile.TemporaryFile(mode="w+b")
    audio_process = None
    frame_count = 0
    started = time.perf_counter()
    last_progress_update = 0.0

    try:
        print("Rendering... please wait. Calculating estimated time remaining...")
        while True:
            ok, frame = capture.read()
            if not ok:
                break
            if args.aspect == "16:9":
                frame = crop_to_aspect(frame, 16 / 9)
            rendered = render_frame(frame, output_width, output_height).encode("utf-8")
            cache.write(struct.pack(">I", len(rendered)))
            cache.write(rendered)
            frame_count += 1
            now = time.perf_counter()
            if now - last_progress_update >= 0.25 or (frame_total and frame_count == frame_total):
                elapsed = now - started
                if frame_total > 0:
                    percent = min(100, int(frame_count * 100 / frame_total))
                    estimated_total = (elapsed / frame_count) * frame_total
                    remaining = max(0, estimated_total - elapsed)
                    progress = f"{percent:3d}% | {frame_count}/{frame_total} frames | elapsed {format_time(elapsed)} | about {format_time(remaining)} left"
                else:
                    progress = f"{frame_count} frames | elapsed {format_time(elapsed)} | remaining time unavailable"
                print(f"\rRendering... please wait | {progress}   ", end="", flush=True)
                last_progress_update = now

        if frame_count == 0:
            print("\nError: no frames found in the video.", file=sys.stderr)
            return 1

        cache.seek(0)
        print(f"\nRendering complete! {frame_count} frames ready. Starting playback...")
        if audio_path:
            audio_process = subprocess.Popen(["afplay", audio_path])

        sys.stdout.write("\033[?25l\033[2J")
        sys.stdout.flush()
        playback_started = time.perf_counter()
        played = 0
        while True:
            frame_start = time.perf_counter()
            header = cache.read(4)
            if not header:
                break
            size = struct.unpack(">I", header)[0]
            rendered = cache.read(size).decode("utf-8")
            sys.stdout.write("\033[H" + rendered)
            sys.stdout.flush()
            played += 1
            remaining = frame_delay - (time.perf_counter() - frame_start)
            if remaining > 0:
                time.sleep(remaining)

    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        capture.release()
        cache.close()
        if audio_process and audio_process.poll() is None:
            audio_process.terminate()
            try:
                audio_process.wait(timeout=1)
            except subprocess.TimeoutExpired:
                audio_process.kill()
        sys.stdout.write("\033[0m\033[?25h\033[2J\033[H")
        sys.stdout.flush()

    duration = time.perf_counter() - started
    actual_fps = played / duration if 'played' in locals() and duration > 0 else 0
    print(f"Playback ended. Pre-rendered {frame_count} frames ({actual_fps:.1f} FPS).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
