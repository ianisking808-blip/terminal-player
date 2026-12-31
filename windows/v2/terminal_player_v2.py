#!/usr/bin/env python3
"""Terminal Player v2 for Windows: ASCII video with optional audio via pygame."""
import os, sys, time
import cv2

CHARS = " .:-=+*#%@"

def main():
    if len(sys.argv) < 2:
        print("Usage: py terminal_player_v2.py video.mp4 [audio.mp3]")
        return 2
    video = os.path.expanduser(sys.argv[1])
    audio = os.path.expanduser(sys.argv[2]) if len(sys.argv) > 2 else None
    cap = cv2.VideoCapture(video)
    if not cap.isOpened():
        print(f"Could not open video: {video}")
        return 1
    mixer = None
    if audio:
        try:
            import pygame
            pygame.mixer.init()
            pygame.mixer.music.load(audio)
            pygame.mixer.music.play()
            mixer = pygame.mixer
        except Exception as exc:
            cap.release()
            print(f"Could not start audio: {exc}")
            print("Install audio support with: py -m pip install pygame")
            return 1
    fps = cap.get(cv2.CAP_PROP_FPS) or 24
    delay = 1 / fps
    try:
        while True:
            start = time.perf_counter()
            ok, frame = cap.read()
            if not ok:
                break
            small = cv2.resize(frame, (80, 24), interpolation=cv2.INTER_AREA)
            gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
            lines = ["".join(CHARS[int(px) * (len(CHARS)-1) // 256] for px in row) for row in gray]
            print("\033[H" + "\n".join(lines), end="", flush=True)
            time.sleep(max(0, delay - (time.perf_counter() - start)))
    except KeyboardInterrupt:
        pass
    finally:
        cap.release()
        if mixer:
            mixer.music.stop()
            mixer.quit()
        print("\033[0m\033[?25h\033[2J")
    return 0

if __name__ == "__main__":
    print("\033[?25l\033[2J", end="")
    raise SystemExit(main())
