# Windows builds

These are Windows-friendly ports of Terminal Player v1–v5. Use Windows Terminal or a recent PowerShell for ANSI colour support.

## Install dependencies

Open PowerShell in the project folder:

```powershell
py -m pip install opencv-python numpy pygame
```

## Choose a version

- `v1/terminal_player_v1.py` — basic ASCII video
- `v2/terminal_player_v2.py` — ASCII video plus optional audio
- `v3/terminal_player_v3.py` — terminal sizing
- `v4/terminal_player_v4.py` — full-colour rendering
- `v5/terminal_player_v5.py` — full-colour player with aspect, width and FPS options

Audio in v2, v4 and v5 uses pygame, so it can play common audio formats supported by the installed pygame/SDL_mixer build. Audio is optional.

Press Ctrl+C to stop playback.
