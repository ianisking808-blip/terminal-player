# Terminal Player for Windows 🪟

**New to this project? Start with version 5.** It has the best features.

## 📥 Download using PowerShell

**1. Open PowerShell.**

**2. Go to your Downloads folder:**

```powershell
cd $HOME\Downloads
```

**3. Download the project from GitHub:**

```powershell
git clone https://github.com/ianisking808-blip/terminal-player.git
```

**4. Open the Windows v5 folder:**

```powershell
cd terminal-player\windows\v5
```

If PowerShell says `git` is not recognised, use the ZIP download instructions below.

## 📦 Download using the GitHub website

1. Open the [Terminal Player GitHub page](https://github.com/ianisking808-blip/terminal-player).
2. Click the green **Code** button.
3. Click **Download ZIP**.
4. Open your Downloads folder.
5. Right-click the ZIP and choose **Extract All**.
6. Open the extracted folder, then go to `windows\v5`.

## 🚀 Quick setup

**1. Install the required packages:**

```powershell
py -m pip install opencv-python numpy pygame
```

**2. Play a video:**

```powershell
py terminal_player_v5.py "C:\Videos\myvideo.mp4"
```

**3. Play a video with music:**

```powershell
py terminal_player_v5.py "C:\Videos\myvideo.mp4" "C:\Music\music.mp3"
```

Replace those example paths with the locations of your own files.

Press **Ctrl + C** to stop playback.

## 📂 Which version?

| Version | What it does |
|---|---|
| **v5** ⭐ | Recommended — full colour, audio, and adjustable settings |
| v4 | Full-colour video and optional audio |
| v3 | Terminal-sized grayscale video |
| v2 | Grayscale video with optional audio |
| v1 | Basic ASCII video |

Each version folder contains its own Python file and README.

## ⚙️ Optional v5 settings

```powershell
# Limit the width
py terminal_player_v5.py "C:\Videos\myvideo.mp4" --width 120

# Limit playback to 20 FPS
py terminal_player_v5.py "C:\Videos\myvideo.mp4" --fps 20

# Preserve the video's original aspect ratio
py terminal_player_v5.py "C:\Videos\myvideo.mp4" --aspect original
```

Use **Windows Terminal** or a recent version of PowerShell for the best colours. 🎬
