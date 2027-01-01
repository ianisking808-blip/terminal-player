# 🎬 Terminal Player

<p align="center">
  <strong>Turn ordinary videos into colourful moving pixels — right inside your terminal.</strong>
  <br>
  Watch videos with audio, full colour, and adjustable playback settings.
</p>

<p align="center">
  <a href="https://github.com/ianisking808-blip/terminal-player"><img src="https://img.shields.io/badge/platform-macOS%20%7C%20Windows-blue" alt="Platforms"></a>
  <img src="https://img.shields.io/badge/python-3.x-blue?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/video-terminal-black" alt="Terminal video">
</p>

---

## 👀 What does it look like?

Your terminal becomes the video screen. The player first pre-renders every frame to a temporary disk cache, then plays the finished frames in the terminal. You'll see a rendering progress indicator before playback starts. This can take time and temporary disk space for long or high-resolution videos.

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

*Preview illustration — the actual output is rendered from your video.*

## 🚀 Quick start

<details open>
<summary><strong>🍎 Mac — easiest way to get started</strong></summary>

**1. Download the project**

Open Terminal and paste:

```bash
cd ~/Downloads
git clone https://github.com/ianisking808-blip/terminal-player.git
cd terminal-player
```

**2. Install the requirements**

```bash
python3 -m pip install opencv-python numpy
```

**3. Play a video**

```bash
python3 terminal_player.py ~/Downloads/video.mp4
```

**4. Add music (optional)**

```bash
python3 terminal_player.py ~/Downloads/video.mp4 ~/Downloads/music.mp3
```

Press **Control + C** to stop playback.

</details>

<details>
<summary><strong>🪟 Windows — quick start</strong></summary>

Open PowerShell and paste:

```powershell
cd $HOME\Downloads
git clone https://github.com/ianisking808-blip/terminal-player.git
cd terminal-player\windows\v5
py -m pip install opencv-python numpy pygame
```

Play a video:

```powershell
py terminal_player_v5.py "C:\Videos\myvideo.mp4"
```

With music:

```powershell
py terminal_player_v5.py "C:\Videos\myvideo.mp4" "C:\Music\music.mp3"
```

</details>

## 📦 Prefer downloading without commands?

1. Click the green **Code** button near the top of this GitHub page.
2. Choose **Download ZIP**.
3. Open your Downloads folder and extract the ZIP file.
4. Open the extracted `terminal-player` folder.
5. Follow the Mac or Windows instructions above.

If `git` is not installed, downloading the ZIP is a good alternative.

## ✨ Features

| Feature | What it means |
|---|---|
| 🌈 Full colour | Draws video using coloured terminal pixels |
| 🧱 Pre-render first | Processes every frame before playback starts for smoother display |
| 🎵 Optional audio | Play a separate music file with your video |
| 📐 Aspect ratio | Use 16:9 or preserve the original shape |
| 🎚️ Width control | Make the terminal output narrower |
| ⚡ FPS limit | Adjust playback speed and performance |
| ⌨️ Simple controls | Stop playback with Ctrl + C |

## 🧭 Which version should I use?

| You're using… | Open this |
|---|---|
| 🍎 Mac | `terminal_player.py` in the main folder |
| 🪟 Windows | [Windows v5](windows/v5/) |
| Older versions | [Mac versions](v1/) · [Windows versions](windows/) |

**Not sure?** Mac users should start with `terminal_player.py`. Windows users should start with **Windows v5**.

## ⚙️ Optional settings (Mac)

Add these options after your video path:

```bash
# Make the output narrower
python3 terminal_player.py ~/Downloads/video.mp4 --width 120

# Limit playback to 20 frames per second
python3 terminal_player.py ~/Downloads/video.mp4 --fps 20

# Keep the video's original shape
python3 terminal_player.py ~/Downloads/video.mp4 --aspect original
```

## 🛠️ Troubleshooting

- **Command not found:** Check that Python 3 is installed. On Windows, use the `py` command.
- **Missing module:** Run the install command for your operating system again.
- **Video looks slow:** Try `--width 100` or `--fps 20`.
- **No sound:** Check that your audio file exists and that your system volume is on.

## 📁 Project layout

```text
terminal-player/
├── terminal_player.py     # Recommended Mac player
├── v1/ ... v5/             # Earlier Mac versions
└── windows/
    ├── README.md
    └── v1/ ... v5/         # Windows versions
```

---

<p align="center">
  <strong>Have fun and enjoy the pixels! 🚀</strong>
  <br>
  <sub>Made for experimenting, learning, and having fun with Python.</sub>
</p>
