#!/usr/bin/env python3
"""Terminal Player V6 for Windows Terminal — full-colour video with keyboard controls."""

import argparse
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import time

import cv2
import numpy as np

try:
    import msvcrt
except ImportError:
    msvcrt = None

try:
    import select
    import termios
    import tty
except ImportError:
    select = termios = tty = None


def parse_args():
    p = argparse.ArgumentParser(
        description="V6 for Windows: colourful terminal video with pause, seek and audio."
    )
    p.add_argument("video", help="Video file")
    p.add_argument("audio", nargs="?", help="Optional separate audio file")
    p.add_argument("--aspect", choices=("original", "16:9"), default="original",
                   help="Keep original shape (default) or crop to 16:9")
    p.add_argument("--width", type=int, default=0,
                   help="Maximum terminal columns; 0 means automatic")
    p.add_argument("--fps", type=float, default=0,
                   help="Playback FPS cap; 0 uses source FPS")
    p.add_argument("--skip", type=float, default=5,
                   help="Seconds to skip with arrow keys (default: 5)")
    return p.parse_args()


def crop_aspect(frame, aspect):
    h, w = frame.shape[:2]
    current = w / h
    if current > aspect:
        nw = max(1, int(h * aspect))
        left = (w - nw) // 2
        return frame[:, left:left + nw]
    nh = max(1, int(w / aspect))
    top = (h - nh) // 2
    return frame[top:top + nh, :]


def render_frame(frame, width, pixel_height):
    sh, sw = frame.shape[:2]
    ow, oh = max(1, width), max(2, pixel_height)
    oh -= oh % 2
    scale = min(ow / sw, oh / sh)
    nw = max(1, int(sw * scale))
    nh = max(2, int(sh * scale))
    nh -= nh % 2
    resized = cv2.resize(frame, (nw, nh), interpolation=cv2.INTER_AREA)
    rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
    canvas = np.zeros((oh, ow, 3), dtype=np.uint8)
    x, y = (ow - nw) // 2, (oh - nh) // 2
    canvas[y:y + nh, x:x + nw] = rgb

    rows = []
    for upper, lower in zip(canvas[0::2], canvas[1::2]):
        out, old_fg, old_bg = [], None, None
        for a, b in zip(upper, lower):
            fg = tuple(int(v) for v in a)
            bg = tuple(int(v) for v in b)
            if fg != old_fg:
                out.append(f"\033[38;2;{fg[0]};{fg[1]};{fg[2]}m")
                old_fg = fg
            if bg != old_bg:
                out.append(f"\033[48;2;{bg[0]};{bg[1]};{bg[2]}m")
                old_bg = bg
            out.append("▀")
        out.append("\033[0m")
        rows.append("".join(out))
    return "\n".join(rows)


def read_key():
    if msvcrt:
        if not msvcrt.kbhit():
            return None
        ch = msvcrt.getwch()
        if ch in ("\x00", "\xe0"):
            code = msvcrt.getwch()
            return {"K": "LEFT", "M": "RIGHT"}.get(code)
        return ch.lower()
    if select and sys.stdin.isatty():
        ready, _, _ = select.select([sys.stdin], [], [], 0)
        if ready:
            ch = sys.stdin.read(1)
            if ch == "\x1b":
                ready, _, _ = select.select([sys.stdin], [], [], 0.015)
                if ready and sys.stdin.read(1) == "[":
                    ready, _, _ = select.select([sys.stdin], [], [], 0.015)
                    if ready:
                        return {"D": "LEFT", "C": "RIGHT"}.get(sys.stdin.read(1))
                return None
            return ch.lower()
    return None


def main():
    args = parse_args()
    if args.width < 0 or args.fps < 0 or args.skip <= 0:
        print("Error: width/FPS must be non-negative and skip must be positive.", file=sys.stderr)
        return 2

    video = os.path.abspath(os.path.expanduser(args.video))
    audio = os.path.abspath(os.path.expanduser(args.audio)) if args.audio else None
    if not os.path.isfile(video):
        print(f"Video not found: {video}", file=sys.stderr)
        return 1
    if audio and not os.path.isfile(audio):
        print(f"Audio not found: {audio}", file=sys.stderr)
        return 1
    if not sys.stdout.isatty() or not sys.stdin.isatty():
        print("Run V6 inside Windows Terminal or PowerShell so its controls can work.", file=sys.stderr)
        return 2

    cap = cv2.VideoCapture(video)
    if not cap.isOpened():
        print(f"Could not open video: {video}", file=sys.stderr)
        return 1

    source_fps = cap.get(cv2.CAP_PROP_FPS)
    if not source_fps or source_fps <= 0:
        source_fps = 30.0
    fps = min(source_fps, args.fps) if args.fps else source_fps
    delay = 1.0 / max(1.0, fps)
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration = total / source_fps if total > 0 else 0

    term = shutil.get_terminal_size((120, 40))
    width = max(1, term.columns - 1)
    if args.width:
        width = min(width, args.width)
    pixel_height = max(2, (term.lines - 3) * 2)
    pixel_height -= pixel_height % 2

    cache = tempfile.TemporaryFile(mode="w+b")
    offsets = []
    started = time.perf_counter()
    last_update = 0
    audio_mixer = None
    old_terminal = None
    played_frames = 0
    exit_reason = "Finished"

    try:
        print("🎬 Terminal Player V6 — preparing your video")
        print("Rendering frames to a temporary cache. Long videos need more time and disk space.")
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            if args.aspect == "16:9":
                frame = crop_aspect(frame, 16 / 9)
            data = render_frame(frame, width, pixel_height).encode("utf-8")
            offsets.append(cache.tell())
            cache.write(struct.pack(">I", len(data)))
            cache.write(data)
            now = time.perf_counter()
            if now - last_update >= 0.25:
                elapsed = now - started
                if total > 0:
                    pct = min(100, len(offsets) * 100 / total)
                    eta = max(0, elapsed / len(offsets) * total - elapsed)
                    line = f"{pct:5.1f}%  {len(offsets)}/{total} frames  elapsed {elapsed:.0f}s  ETA {eta:.0f}s"
                else:
                    line = f"{len(offsets)} frames rendered  elapsed {elapsed:.0f}s"
                print("\r" + line + " " * 8, end="", flush=True)
                last_update = now

        if not offsets:
            print("\nNo readable video frames were found.", file=sys.stderr)
            return 1

        cap.release()
        cache.flush()
        print(f"\n✓ Ready: {len(offsets)} frames. Starting V6…")
        if audio:
            try:
                import pygame
                pygame.mixer.init()
                pygame.mixer.music.load(audio)
                audio_mixer = pygame.mixer
            except Exception as exc:
                print(f"Audio could not be loaded: {exc}", file=sys.stderr)
                print("Install audio support: py -m pip install pygame", file=sys.stderr)
                return 1

        if termios and sys.stdin.isatty():
            old_terminal = termios.tcgetattr(sys.stdin.fileno())
            tty.setcbreak(sys.stdin.fileno())

        sys.stdout.write("\033[?25l\033[2J")
        sys.stdout.flush()
        index = 0
        paused = False
        next_frame = time.perf_counter()
        playback_start = next_frame
        last_status = 0
        if audio_mixer:
            audio_mixer.music.play()

        while index < len(offsets):
            key = read_key()
            if key in ("q", "\x03"):
                exit_reason = "Stopped by user"
                break
            if key == " ":
                paused = not paused
                if audio_mixer:
                    audio_mixer.music.pause() if paused else audio_mixer.music.unpause()
                next_frame = time.perf_counter()
            elif key == "r":
                index = 0
                if audio_mixer:
                    audio_mixer.music.stop()
                    audio_mixer.music.play()
                next_frame = time.perf_counter()
            elif key in ("LEFT", "RIGHT"):
                jump = max(1, int(args.skip * source_fps))
                index = max(0, min(len(offsets) - 1,
                                   index + (jump if key == "RIGHT" else -jump)))
                if audio_mixer:
                    audio_mixer.music.play()
                    try:
                        audio_mixer.music.set_pos(index / source_fps)
                    except Exception:
                        pass
                next_frame = time.perf_counter()

            if paused:
                now = time.perf_counter()
                if now - last_status > 0.25:
                    sys.stdout.write(f"\033[{pixel_height // 2 + 1};1H\033[2K⏸ PAUSED  |  Space resume  Q quit")
                    sys.stdout.flush()
                    last_status = now
                time.sleep(0.03)
                continue

            if time.perf_counter() < next_frame:
                time.sleep(min(0.01, next_frame - time.perf_counter()))
                continue

            cache.seek(offsets[index])
            size = struct.unpack(">I", cache.read(4))[0]
            frame_text = cache.read(size).decode("utf-8")
            sys.stdout.write("\033[H" + frame_text)
            now = time.perf_counter()
            if now - last_status >= 0.2:
                elapsed = index / source_fps
                total_text = f"{duration:.1f}s" if duration else "?"
                status = (f"▶ V6  {index + 1}/{len(offsets)}  "
                          f"{elapsed:.1f}s / {total_text}  "
                          f"{fps:.1f} FPS  |  Space pause  ←/→ seek {args.skip:g}s  "
                          f"R restart  Q quit")
                sys.stdout.write(f"\033[{pixel_height // 2 + 1};1H\033[2K{status[:term.columns]}")
                sys.stdout.flush()
                last_status = now
            played_frames += 1
            index += 1
            next_frame += delay
            if next_frame < time.perf_counter() - delay:
                next_frame = time.perf_counter()

        if audio_mixer:
            audio_mixer.music.stop()
            audio_mixer.quit()
        if exit_reason == "Finished":
            print("\n✓ Video finished.")
        else:
            print(f"\n{exit_reason}.")
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        cap.release()
        cache.close()
        if audio_mixer:
            try:
                audio_mixer.music.stop()
                audio_mixer.quit()
            except Exception:
                pass
        if old_terminal is not None:
            termios.tcsetattr(sys.stdin.fileno(), termios.TCSADRAIN, old_terminal)
        sys.stdout.write("\033[0m\033[?25h\033[2J\033[H")
        sys.stdout.flush()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
