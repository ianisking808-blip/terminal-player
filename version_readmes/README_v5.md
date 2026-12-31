# Terminal Player — Version 5

Version 5 is the full-colour terminal player and the latest documented development stage.

## Features

- Full-colour terminal rendering.
- Uses Unicode half-block characters to display two pixel rows per terminal line.
- Fits the output to the terminal.
- Supports a 16:9 aspect ratio by default, with an original-aspect option.
- Supports a width limit and an FPS cap.
- Can play a separate audio file on macOS.
- Handles Ctrl+C and restores the terminal cursor.

## Requirements

- Python 3
- OpenCV
- NumPy
- macOS `afplay` for separate audio playback

Install:

```bash
python3 -m pip install opencv-python numpy
```

## Run

```bash
python3 terminal_player_v5.py ~/Downloads/video.mp4
```

With a separate audio file:

```bash
python3 terminal_player_v5.py ~/Downloads/video.mp4 ~/Downloads/audio.mp3
```

Useful options, if supported by the versioned script:

```bash
python3 terminal_player_v5.py ~/Downloads/video.mp4 --width 120
python3 terminal_player_v5.py ~/Downloads/video.mp4 --fps 20
python3 terminal_player_v5.py ~/Downloads/video.mp4 --aspect original
```

## About this version

This guide documents the full-colour player stage. The repository's current `terminal_player.py` remains the main latest-version entry point.
