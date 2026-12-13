# short-video-pipeline

A Claude Code plugin with two skills:

- **short-video** makes vertical "The Entire History of X" shorts in a chibi cartoon style. Each short is code: it has an AI voice, lip sync, and captions timed to every word, and HyperFrames renders it.
- **zernio-post** posts the finished video to TikTok, YouTube Shorts, Instagram Reels, Facebook Reels and other channels through Zernio. It works with several Zernio keys, one per brand.

Examples: `shorts/coffee` (45 s) and `shorts/tea` (11 s).

## Install

In Claude Code:

```
/plugin marketplace add thanhthuduc99/short-video-pipeline
/plugin install short-video-pipeline@short-video-pipeline
```

Requirements:

- **Python packages:** `pip install numpy pillow faster-whisper requests`
- **Tools:** Node 18+ and ffmpeg on PATH.
- **Voice key:** `VIVIBE_API_KEY` as an environment variable, or in a `.env` file in your project folder or a parent folder.
- **Zernio keys:** add one per brand from your own terminal. The input is hidden, and the key is saved to `~/.zernio/.env`.

  ```
  python <plugin folder>/scripts/zernio_keys.py add brand1
  python <plugin folder>/scripts/zernio_keys.py add brand2
  python <plugin folder>/scripts/zernio_keys.py list
  ```

Then ask Claude to "make a short about the history of X", and later to "post it to brand1 TikTok and YouTube".

## Without the plugin

You can also run the scripts directly:

```
python scripts/new_short.py ../my-short
python scripts/zernio_post.py accounts
python scripts/zernio_post.py post ../my-short/out/short-vo.mp4 --caption "..." --to brand1:all
```

The post command only prints its plan until you add `--confirm`.
