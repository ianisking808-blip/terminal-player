#!/usr/bin/env python3
"""Terminal Player v2: ASCII video with optional macOS audio."""
import os, subprocess, sys, time
import cv2

CHARS = " .:-=+*#%@"

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 terminal_player_v2.py video.mp4 [audio.mp3]")
        return 2
    video = os.path.expanduser(sys.argv[1])
    audio = os.path.expanduser(sys.argv[2]) if len(sys.argv) > 2 else None
    cap = cv2.VideoCapture(video)
    if not cap.isOpened():
        print(f"Could not open video: {video}")
        return 1
    audio_proc = None
    if audio:
        if sys.platform != "darwin":
            print("Separate audio playback in v2 requires macOS.")
            cap.release()
            return 1
        audio_proc = subprocess.Popen(["afplay", audio])
    fps = cap.get(cv2.CAP_PROP_FPS) or 24
    delay = 1 / fps
    try:
        while True:
            start = time.perf_counter()
            ok, frame = cap.read()
            if not ok:
                break
            small = cv2.resize(frame, (80, 24))
            gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
            lines = ["".join(CHARS[int(px) * (len(CHARS)-1) // 256] for px in row) for row in gray]
            print("\033[H" + "\n".join(lines), end="", flush=True)
            time.sleep(max(0, delay - (time.perf_counter() - start)))
    except KeyboardInterrupt:
        pass
    finally:
        cap.release()
        if audio_proc and audio_proc.poll() is None:
            audio_proc.terminate()
        print("\033[0m\033[?25h\033[2J")
    return 0

if __name__ == "__main__":
    print("\033[?25l\033[2J", end="")
    raise SystemExit(main())
