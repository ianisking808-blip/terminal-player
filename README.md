# 🎬 Terminal Player

<p align="center">
  <strong>Turn videos into colourful moving pixels — right inside your terminal.</strong><br>
  Now with V6 keyboard controls, optional audio, seek, pause, and restart.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/platform-macOS%20%7C%20Windows-blue" alt="Platforms">
  <img src="https://img.shields.io/badge/python-3.x-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/latest-V6-brightgreen" alt="V6">
</p>

## ⭐ Start here: V6

V6 is the newest version for both Mac and Windows. It renders full-colour video in your terminal and adds interactive playback controls.

| Platform | V6 folder |
|---|---|
| 🍎 macOS | [macOS V6](v6/) |
| 🪟 Windows | [Windows V6](windows/v6/) |

### macOS quick start

```bash
cd ~/Downloads
git clone https://github.com/ianisking808-blip/terminal-player.git
cd terminal-player/v6
python3 -m pip install opencv-python numpy pygame
python3 terminal_player_v6.py ~/Downloads/video.mp4
```

With music:

```bash
python3 terminal_player_v6.py ~/Downloads/video.mp4 ~/Downloads/music.mp3
```

### Windows quick start

Open PowerShell:

```powershell
cd $HOME\Downloads
git clone https://github.com/ianisking808-blip/terminal-player.git
cd terminal-player\windows\v6
py -m pip install opencv-python numpy pygame
py terminal_player_v6.py "C:\Videos\video.mp4"
```

With music:

```powershell
py terminal_player_v6.py "C:\Videos\video.mp4" "C:\Music\music.mp3"
```

## 🎮 V6 controls

| Key | Action |
|---|---|
| Space | Pause / resume |
| ← / → | Seek backward / forward 5 seconds |
| R | Restart |
| Q | Quit |
| Ctrl + C | Emergency stop |

## ✨ V6 features

- 🌈 Full 24-bit colour using Unicode half-block pixels.
- 📐 Original aspect ratio by default, with optional 16:9 crop.
- 🧠 Pre-render progress with elapsed time and estimated remaining time.
- ⏯️ Pause and resume without losing your place.
- ⏩ Arrow-key seeking and instant restart.
- 🎵 Optional separate audio track.
- 📊 Live playback position and FPS display.
- 🖥️ Automatic terminal sizing, plus width and FPS options.
- 🍎 macOS and 🪟 Windows versions.

## ⚙️ Useful options

```bash
# Narrower output
python3 terminal_player_v6.py ~/Downloads/video.mp4 --width 120

# Limit playback rate
python3 terminal_player_v6.py ~/Downloads/video.mp4 --fps 24

# Crop to widescreen
python3 terminal_player_v6.py ~/Downloads/video.mp4 --aspect 16:9

# Seek in 10-second jumps
python3 terminal_player_v6.py ~/Downloads/video.mp4 --skip 10
```

On Windows, replace `python3` with `py`.

## 📦 Download without Git

1. Click the green **Code** button at the top of this page.
2. Choose **Download ZIP**.
3. Extract the ZIP.
4. Open `v6` (Mac) or `windows/v6` (Windows).
5. Install the requirements and run the command above.

## 🗂️ Project versions

- [Mac V6](v6/)
- [Windows V6](windows/v6/)
- [Older Mac versions](v1/)
- [Older Windows versions](windows/)

## ⚠️ Notes

V6 pre-renders frames to a temporary disk cache before playback. Large or long videos can take time and need free disk space. Reduce `--width` to speed up rendering. Separate audio seeking is best-effort and depends on the audio format.

Have fun and enjoy the pixels! 🚀
