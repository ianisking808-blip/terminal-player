#!/usr/bin/env python3
"""Terminal Player v3: terminal-sized grayscale video with aspect preservation."""
import argparse, time, shutil
import cv2

CHARS = " .:-=+*#%@"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("video")
    parser.add_argument("--width", type=int, default=0, help="Maximum terminal columns")
    args = parser.parse_args()
    cap = cv2.VideoCapture(args.video)
    if not cap.isOpened():
        raise SystemExit(f"Could not open video: {args.video}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 24
    delay = 1 / fps
    try:
        while True:
            start = time.perf_counter()
            ok, frame = cap.read()
            if not ok:
                break
            term = shutil.get_terminal_size((100, 30))
            cols = min(term.columns - 1, args.width) if args.width else term.columns - 1
            cols = max(10, cols)
            # Terminal characters are taller than they are wide; compensate with 0.5.
            rows = max(4, int(cols * frame.shape[0] / frame.shape[1] * 0.5))
            rows = min(rows, term.lines - 1)
            small = cv2.resize(frame, (cols, rows), interpolation=cv2.INTER_AREA)
            gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
            lines = ["".join(CHARS[int(px) * (len(CHARS)-1) // 256] for px in row) for row in gray]
            print("\033[H" + "\n".join(lines), end="", flush=True)
            time.sleep(max(0, delay - (time.perf_counter() - start)))
    except KeyboardInterrupt:
        pass
    finally:
        cap.release()
        print("\033[0m\033[?25h\033[2J")
    return 0

if __name__ == "__main__":
    print("\033[?25l\033[2J", end="")
    raise SystemExit(main())
