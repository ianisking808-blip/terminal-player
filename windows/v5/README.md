# Terminal Player v5 — Windows

Full-colour terminal player with optional audio, aspect selection, width limit and FPS cap.

## Install

```powershell
py -m pip install opencv-python numpy pygame
```

## Run

```powershell
py terminal_player_v5.py C:\\Users\\YourName\\Videos\\video.mp4
py terminal_player_v5.py C:\\Users\\YourName\\Videos\\video.mp4 C:\\Users\\YourName\\Music\\audio.mp3
```

Options:

```powershell
py terminal_player_v5.py C:\\Videos\\video.mp4 --width 120
py terminal_player_v5.py C:\\Videos\\video.mp4 --fps 20
py terminal_player_v5.py C:\\Videos\\video.mp4 --aspect original
```

Audio uses pygame. Windows Terminal is recommended for true-colour ANSI output. Press Ctrl+C to stop.
