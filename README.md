# Terminal Player 🎬

**Play a video in your terminal.** This project turns videos into colourful moving characters right inside your terminal window.

## 📥 How to download

1. Open the [Terminal Player GitHub page](https://github.com/ianisking808-blip/terminal-player).
2. Click the green **Code** button.
3. Click **Download ZIP**.
4. Wait for the ZIP file to download.
5. Open your Downloads folder and extract/unzip the file.
6. Open the extracted **terminal-player-main** folder.

You now have the project on your computer!

## 👋 Start here (Mac)

**1. Open Terminal.**

**2. Go into the downloaded project folder:**

```bash
cd ~/Downloads/terminal-player-main
```

**3. Install the requirements:**

```bash
python3 -m pip install opencv-python numpy
```

**4. Play a video** (change the example filename to your video):

```bash
python3 terminal_player.py ~/Downloads/video.mp4
```

**5. Add music (optional):**

```bash
python3 terminal_player.py ~/Downloads/video.mp4 ~/Downloads/music.mp3
```

**6. Stop the video:** press **Control + C**.

## 🪟 Using Windows?

Go to the **[Windows folder](windows/)** and follow its download and setup guide.

## 📁 Which file should I use?

| File or folder | What it is |
|---|---|
| `terminal_player.py` | Recommended Mac version — start here |
| `v1` to `v5` | Earlier Mac versions, kept for comparison |
| `windows/` | Versions made for Windows |

**Not sure?** If you're on a Mac, use `terminal_player.py`. If you're on Windows, use the files inside `windows/v5/`.

## ⚙️ Optional settings (Mac)

Make the video narrower (can improve speed):

```bash
python3 terminal_player.py ~/Downloads/video.mp4 --width 120
```

Limit playback to 20 FPS:

```bash
python3 terminal_player.py ~/Downloads/video.mp4 --fps 20
```

Keep the video's original shape instead of cropping to 16:9:

```bash
python3 terminal_player.py ~/Downloads/video.mp4 --aspect original
```

## 💡 Tips

- Replace the example file paths with the actual names of your files.
- Put quotes around paths that contain spaces.
- Use a modern terminal for the best colours.
- High quality and high FPS can make the terminal work harder.

Have fun! 🚀
