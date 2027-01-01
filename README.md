# Terminal Player 🎬

**Play a video in your terminal.** This project turns videos into colourful moving characters right inside your terminal window.

## 👋 Start here (Mac)

You only need these steps:

**1. Install the requirements** — open Terminal and paste:

```bash
python3 -m pip install opencv-python numpy
```

**2. Run a video** — replace the file name with your video:

```bash
python3 terminal_player.py ~/Downloads/video.mp4
```

**3. Add music (optional):**

```bash
python3 terminal_player.py ~/Downloads/video.mp4 ~/Downloads/music.mp3
```

**4. Stop the video:** press **Control + C**.

## 🪟 Using Windows?

Go to the **[Windows folder](windows/)** and follow its short guide.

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
