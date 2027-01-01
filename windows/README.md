# Terminal Player for Windows 🪟

**New to this project? Start with version 5.** It has the best features.

## 📥 How to download

1. Open the [Terminal Player GitHub page](https://github.com/ianisking808-blip/terminal-player).
2. Click the green **Code** button.
3. Click **Download ZIP**.
4. Open your Downloads folder.
5. Right-click the downloaded ZIP and choose **Extract All**.
6. Open the extracted **terminal-player-main** folder.

## 🚀 Quick setup

**1. Open PowerShell** in the extracted `terminal-player-main` folder.

If PowerShell is not already open there, you can open the folder in File Explorer, click the address bar, type `powershell`, and press Enter.

**2. Install the required packages:**

```powershell
py -m pip install opencv-python numpy pygame
```

**3. Open the v5 folder:**

```powershell
cd windows\v5
```

**4. Play a video:**

```powershell
py terminal_player_v5.py "C:\Videos\myvideo.mp4"
```

**5. Play a video with music:**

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
