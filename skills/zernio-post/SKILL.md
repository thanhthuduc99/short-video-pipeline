---
name: zernio-post
description: Post a finished video (short, reel) to many social channels at once (TikTok, YouTube Shorts, Instagram Reels, Facebook Reels and others) through Zernio, with several Zernio API keys (one per brand or workspace). Also adds, lists and removes Zernio keys. Use when asked to post, publish, schedule or cross-post a video, "đăng lên các kênh", "đăng Zernio", or to add a Zernio key.
---

# Post a video through Zernio

Scripts are in `${CLAUDE_PLUGIN_ROOT}/scripts/`. They need Python with `requests`, and they use Zernio API v2 (`https://api.zernio.com/v2`).

## Keys: one per brand or workspace

- **Never ask for a key in chat, and never print one.** To add a key, ask the user to run this in their own terminal. The input is hidden.

  ```
  python ${CLAUDE_PLUGIN_ROOT}/scripts/zernio_keys.py add <name>
  ```

  It checks the key against Zernio, then saves it to `~/.zernio/.env` as `ZERNIO_API_KEY__<NAME>`.
- Where keys are read from, first match wins:
  1. Environment variables: `ZERNIO_API_KEY` (named `default`) and `ZERNIO_API_KEY__<NAME>`.
  2. A `.env` file in the current folder or one of its parents.
  3. `~/.zernio/.env`.
- `python zernio_keys.py list` shows each key's name, its account count (or the HTTP error) and where it comes from. It never shows the key itself.
- `python zernio_keys.py remove <name>` deletes a key from `~/.zernio/.env`.

## Post

1. **See the targets.** `python zernio_post.py accounts` lists every key with its connected accounts: platform, username, id. If a key fails, it is skipped with the HTTP error.
2. **Dry run.** Without `--confirm` the script only prints the plan.

   ```
   python zernio_post.py post out/short-vo.mp4 --caption "..." --to brand1:tiktok --to brand1:youtube --to brand2:all [--title "..."] [--ai]
   ```

   - `--to KEY:PLATFORM[:USERNAME]` picks the accounts. `PLATFORM` can be `all`.
   - `--title` sets the YouTube and Facebook Reel title. It defaults to the first line of the caption.
   - `--ai` labels the video as AI-made on TikTok, YouTube, Instagram and Facebook. Use it for videos with an AI voice or AI images.
   - `--schedule 2027-01-01T09:00 --tz Asia/Ho_Chi_Minh` schedules the post. `--draft` saves it without publishing.
   - `--private` posts as TikTok SELF_ONLY and YouTube private. Use it for a first test.
3. **Confirm, then post.** Show the user the plan: accounts, caption, and whether it goes out now, scheduled or as a draft. Re-run with `--confirm` only after a clear yes in chat. Posting is public and cannot be fully undone.
4. **Check.** `python zernio_post.py status <key> <post id>` shows each platform's status and post URL. TikTok can take a few minutes to show its URL.

## Notes

- Each key uploads the video once, then makes one post covering all of that key's chosen accounts.
- Zernio answers 409 when the same video and caption go to the same account within 24 h. Change the caption or wait.
- Facebook allows 30 API Reels per Page per 24 h. YouTube makes a vertical video of 3 minutes or less a Short automatically.
