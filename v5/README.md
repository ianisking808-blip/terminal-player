# Terminal Player v5

Full-colour terminal video player with optional audio, 16:9 or original aspect mode, width limit, FPS cap, and clean Ctrl+C exit.

## Install

```bash
python3 -m pip install opencv-python numpy
```

## Run

```bash
python3 terminal_player_v5.py ~/Downloads/video.mp4
python3 terminal_player_v5.py ~/Downloads/video.mp4 ~/Downloads/audio.mp3
```

Options:

```bash
python3 terminal_player_v5.py ~/Downloads/video.mp4 --width 120
python3 terminal_player_v5.py ~/Downloads/video.mp4 --fps 20
python3 terminal_player_v5.py ~/Downloads/video.mp4 --aspect original
```

Separate audio playback uses macOS `afplay`. Press Ctrl+C to stop.