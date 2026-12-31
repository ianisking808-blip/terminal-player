# Terminal Player — Version 1

A simple Python terminal video player that displays video frames as text in your terminal.

## Features

- Plays a video file in the terminal.
- Uses OpenCV to read video frames.
- Converts frames into terminal-friendly characters.
- Keeps playback moving at approximately the video's frame rate.
- Press **Ctrl+C** to stop playback.

## Requirements

- Python 3
- OpenCV

Install OpenCV:

```bash
python3 -m pip install opencv-python
```

## Run

Place `terminal_player_v1.py` in your project folder, then run:

```bash
python3 terminal_player_v1.py ~/Downloads/badapple.mp4
```

Replace the video path with the path to your own video.

## Notes

This is the first, basic version of Terminal Player. Later versions build on it with improved rendering, sizing, colour, and audio support.

## License

Choose a license before redistributing this project.
