# 🎬 Terminal Player V6 — macOS

**The recommended Mac version.** Full-colour terminal video with keyboard controls, optional audio, automatic sizing, and a pre-render progress display.

## Install

```bash
python3 -m pip install opencv-python numpy pygame
```

## Run

```bash
python3 terminal_player_v6.py ~/Downloads/video.mp4
```

With a separate music file:

```bash
python3 terminal_player_v6.py ~/Downloads/video.mp4 ~/Downloads/music.mp3
```

## Controls

| Key | Action |
|---|---|
| Space | Pause / resume |
| ← / → | Seek backward / forward (5 seconds by default) |
| R | Restart video |
| Q | Quit |
| Ctrl + C | Emergency stop |

## Options

```bash
# Preserve original video shape (default)
python3 terminal_player_v6.py ~/Downloads/video.mp4 --aspect original

# Crop to widescreen 16:9
python3 terminal_player_v6.py ~/Downloads/video.mp4 --aspect 16:9

# Limit width and playback FPS
python3 terminal_player_v6.py ~/Downloads/video.mp4 --width 120 --fps 24

# Change arrow-key seek distance to 10 seconds
python3 terminal_player_v6.py ~/Downloads/video.mp4 --skip 10
```

V6 pre-renders frames to a temporary disk cache before playback. Large videos can take time and need free disk space. Use a smaller `--width` to reduce rendering time and cache size. Audio seeking depends on the audio format and may be approximate.

Use a real terminal window. For best colour support, use the built-in macOS Terminal or iTerm2.
