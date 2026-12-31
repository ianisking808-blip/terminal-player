#!/usr/bin/env python3
"""Terminal Player v1: basic grayscale ASCII video."""
import sys, time
import cv2

CHARS = " .:-=+*#%@"

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 terminal_player_v1.py video.mp4")
        return 2
    cap = cv2.VideoCapture(sys.argv[1])
    if not cap.isOpened():
        print("Could not open video.")
        return 1
    fps = cap.get(cv2.CAP_PROP_FPS) or 24
    delay = 1 / fps
    try:
        while True:
            start = time.perf_counter()
            ok, frame = cap.read()
            if not ok:
                break
            h, w = frame.shape[:2]
            cols, rows = 80, 24
            small = cv2.resize(frame, (cols, rows))
            gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
            lines = []
            for row in gray:
                lines.append("".join(CHARS[int(px) * (len(CHARS)-1) // 256] for px in row))
            print("\033[H" + "\n".join(lines), end="", flush=True)
            time.sleep(max(0, delay - (time.perf_counter() - start)))
    except KeyboardInterrupt:
        pass
    finally:
        cap.release()
        print("\033[0m\033[?25h")
    return 0

if __name__ == "__main__":
    print("\033[?25l\033[2J", end="")
    raise SystemExit(main())
