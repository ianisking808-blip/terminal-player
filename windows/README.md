# 🪟 Terminal Player for Windows

<p align="center">
  <strong>Play colourful videos right inside Windows Terminal or PowerShell.</strong>
  <br>
  Start with <strong>v5</strong> — it's the recommended Windows version.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/platform-Windows-blue?logo=windows" alt="Windows">
  <img src="https://img.shields.io/badge/python-3.x-blue?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/recommended-v5-brightgreen" alt="Recommended v5">
</p>

---

## 🚀 Get started in a few minutes

### 1. Download the project

Open **PowerShell** and paste these commands:

```powershell
cd $HOME\Downloads
git clone https://github.com/ianisking808-blip/terminal-player.git
cd terminal-player\windows\v5
```

If you see an error saying `git` is not recognised, use the ZIP method below.

### 2. Install what you need

```powershell
py -m pip install opencv-python numpy pygame
```

### 3. Play a video

Change the example path to the location of your video:

```powershell
py terminal_player_v5.py "C:\Videos\myvideo.mp4"
```

### 4. Add music (optional)

```powershell
py terminal_player_v5.py "C:\Videos\myvideo.mp4" "C:\Music\music.mp3"
```

Press **Ctrl + C** to stop the video.

---

## 📦 Download without using commands

1. Open the [Terminal Player repository](https://github.com/ianisking808-blip/terminal-player).
2. Click the green **Code** button.
3. Choose **Download ZIP**.
4. Open your Downloads folder.
5. Right-click the ZIP file and choose **Extract All**.
6. Open the extracted folder, then open `windows\v5`.
7. Follow steps 2–4 above.

## 👀 What does it look like?

The player converts your video into colourful characters in the terminal.

```text
┌──────────────────────────────────────────────┐
│  TERMINAL PLAYER                         ●   │
├──────────────────────────────────────────────┤
│                                              │
│       ░▒▓  COLOURFUL VIDEO FRAMES  ▓▒░       │
│       ▓▒░  PLAYING IN YOUR TERMINAL ░▒▓      │
│                                              │
│             ♪  VIDEO + AUDIO  ♪              │
└──────────────────────────────────────────────┘
```

*Preview illustration — your actual video is rendered live in the terminal.*

## ✨ Features

- 🌈 Full-colour terminal video.
- 🧱 Pre-renders the video to a temporary disk cache before playback, with a progress indicator.
- 🎵 Optional music playback.
- 📐 16:9 or original aspect ratio.
- 🎚️ Adjustable output width.
- ⚡ Adjustable FPS limit.

## ⚙️ Optional settings

Run these from the `windows\v5` folder:

```powershell
# Make the video narrower
py terminal_player_v5.py "C:\Videos\myvideo.mp4" --width 120

# Limit playback to 20 FPS
py terminal_player_v5.py "C:\Videos\myvideo.mp4" --fps 20

# Preserve the original video shape
py terminal_player_v5.py "C:\Videos\myvideo.mp4" --aspect original
```

## 🧭 Which version?

| Version | Description |
|---|---|
| **v5 ⭐ Recommended** | Full colour, audio, and adjustable settings |
| v4 | Full-colour video and optional audio |
| v3 | Terminal-sized grayscale video |
| v2 | Grayscale video with optional audio |
| v1 | Basic ASCII video |

Each version folder contains its own Python file and README.

## 🛠️ Troubleshooting

- **`py` is not recognised:** Install Python 3 and enable the option to add Python to PATH.
- **Missing module:** Run the install command again.
- **Colours look wrong:** Use [Windows Terminal](https://aka.ms/terminal) or an up-to-date PowerShell.
- **Playback is slow:** Try `--width 100` or `--fps 20`.

---

<p align="center"><strong>Enjoy the terminal video magic! 🎬</strong></p>
