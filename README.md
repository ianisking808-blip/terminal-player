# Terminal Video Player 🎬

Play MP4 videos as full-colour block art directly in macOS Terminal, with optional audio.

## Features
- True-colour ANSI output using Unicode half-block characters.
- Optional audio playback through macOS `afplay`.
- Widescreen 16:9 mode (center-crops to 16:9) or original aspect mode.
- Fits the current Terminal window.
- Ctrl+C exits cleanly and restores the cursor.
- Adjustable output width and FPS cap.

## Requirements
- macOS
- Python 3
- OpenCV

Install OpenCV:

```bash
python3 -m pip install opencv-python
```

## Usage

Video only:

```bash
python3 terminal_player.py ~/Downloads/video.mp4
```

Video with audio:

```bash
python3 terminal_player.py ~/Downloads/video.mp4 ~/Downloads/audio.mp3
```

Example:

```bash
python3 terminal_player.py ~/Downloads/rickroll.mp4 ~/Downloads/rickroll.mp3
```

Press **Control+C** to stop.

## Performance options

Limit output width for faster rendering:

```bash
python3 terminal_player.py video.mp4 --width 120
```

Limit rendering to 20 FPS:

```bash
python3 terminal_player.py video.mp4 --fps 20
```

Preserve the source video's shape rather than cropping to 16:9:

```bash
python3 terminal_player.py video.mp4 --aspect original
```

## Notes
- Terminal rendering is CPU- and terminal-emulator-intensive. High resolutions and high FPS may not be achievable on every Mac.
- In 16:9 mode, vertical videos are center-cropped; they are not stretched.
- Audio uses macOS `afplay`. If no audio file is supplied, playback is silent.
- Use a modern terminal that supports 24-bit true colour and Unicode block characters.

## License
MIT
