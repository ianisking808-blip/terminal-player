#!/usr/bin/env python3
"""Terminal Player v4: true-colour half-block video with optional macOS audio."""
import argparse, os, shutil, subprocess, sys, time
import cv2
import numpy as np

def render(frame, width, height):
    h, w = frame.shape[:2]
    scale = min(width / w, height / h)
    nw, nh = max(1, int(w * scale)), max(2, int(h * scale))
    nh -= nh % 2
    rgb = cv2.cvtColor(cv2.resize(frame, (nw, nh), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)
    canvas = np.zeros((height, width, 3), dtype=np.uint8)
    x, y = (width - nw)//2, (height - nh)//2
    canvas[y:y+nh, x:x+nw] = rgb
    output = []
    for top, bottom in zip(canvas[0::2], canvas[1::2]):
        line = []
        for a, b in zip(top, bottom):
            line.append(f"\033[38;2;{a[0]};{a[1]};{a[2]}m\033[48;2;{b[0]};{b[1]};{b[2]}m▀")
        line.append("\033[0m")
        output.append("".join(line))
    return "\n".join(output)

def main():
    p = argparse.ArgumentParser(description="Play full-colour video in your terminal.")
    p.add_argument("video")
    p.add_argument("audio", nargs="?")
    args = p.parse_args()
    video = os.path.expanduser(args.video)
    audio = os.path.expanduser(args.audio) if args.audio else None
    cap = cv2.VideoCapture(video)
    if not cap.isOpened():
        raise SystemExit(f"Could not open video: {video}")
    audio_proc = None
    if audio:
        if sys.platform != "darwin":
            cap.release()
            raise SystemExit("Separate audio playback requires macOS afplay.")
        audio_proc = subprocess.Popen(["afplay", audio])
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    delay = 1 / fps
    try:
        while True:
            start = time.perf_counter()
            ok, frame = cap.read()
            if not ok:
                break
            term = shutil.get_terminal_size((120, 40))
            width, height = max(1, term.columns - 1), max(2, (term.lines - 1) * 2)
            print("\033[H" + render(frame, width, height), end="", flush=True)
            time.sleep(max(0, delay - (time.perf_counter() - start)))
    except KeyboardInterrupt:
        pass
    finally:
        cap.release()
        if audio_proc and audio_proc.poll() is None:
            audio_proc.terminate()
        print("\033[0m\033[?25h\033[2J\033[H")
    return 0

if __name__ == "__main__":
    print("\033[?25l\033[2J", end="")
    raise SystemExit(main())
