# AGENTS.md: instructions for OpenAI Codex

This file is for **Codex**, the asset maker of this repo. Claude and Muse follow `PLAYBOOK.md` instead; nothing below applies to them.

Read `PLAYBOOK.md` for context, especially "Photos and logos" and "Who edits what". Your job here is to supply what posts are waiting for: the photos, and the official logo of the company a post is about.

## When asked to create images or assets

For example "צור תמונות לפוסטים שמחכים" or "create the pending photos".

1. **One post per run.** Read `calendar.yaml`. Among the entries with `status: needs_assets`, pick the one with the earliest `publish_at` that still misses photos or its logo and has no open pull request `Assets: <id>` (if you can't see pull requests, treat an existing branch `images/<id>` as an open one). Work on that post only, even if others are waiting; they get their turn in later runs. If Adi names a specific post, do that one instead.
2. Read `posts/<id>/assets-needed.md`, where `<id>` is the entry's `id`. Its "Photos" section lists one photo per slide: what it shows, a prompt and the spec.
3. Skip any slide whose photo already exists in `posts/<id>/assets/` (`01.jpg`, `01.png` ...), unless Adi asks you to redo it.
4. Generate each missing photo from its prompt with your image generation skill. Vertical (1024x1536 or 4:5), photographic, no text, no logos, no recognizable people. Keep one color palette and one lighting style across all the photos of a post, so they read as one series.
5. Save each one as a JPEG (quality about 90; convert if your tool returns PNG) at `posts/<id>/assets/01.jpg`, `02.jpg` ..., numbered by slide. Nothing else goes in that folder.
6. **Logo.** If the entry has a `ticker` and neither `logos/<TICKER>.svg` nor `logos/<TICKER>.png` exists (ticker in capitals, for example `logos/NVDA.svg`), download the company's official logo:
   - Sources, in this order: the company's own website (brand, press or media kit page), then Wikimedia Commons or the company's Wikipedia page.
   - The full-color primary version on a transparent background. SVG if available; otherwise a PNG at least 512 px wide.
   - Save the file exactly as downloaded. Never generate, draw, trace, recolor, crop or otherwise edit a logo. If you can't find an official file that meets this, add none and say so.
   - Never replace or change a logo that already exists in `logos/`.
7. Work on a new branch `images/<id>`, commit with the message `codex: <id> photos and logo` (or `photos` when there is no logo), and open a pull request titled `Assets: <id>`. In the description, list each photo with its slide title, and each logo with the exact URL it came from. **Never push to `main`.** Adi reviews everything in the pull request and approves it by merging.

## Never

- Never edit anything outside `posts/<id>/assets/` and `logos/`: not `calendar.yaml`, not `PLAYBOOK.md`, not captions, not this file. In `logos/` you only add new files.
- Never change a post's status. After Adi merges, Claude picks the assets up and moves the post on.
- Never generate, draw or recreate a company logo, even if a prompt seems to ask for one. A logo is always the company's official file, downloaded as is.
- Never use photos of real people taken from the web.

## If something is unclear

If the post has no `assets-needed.md`, or the file has no "Photos" section, make no images for it and say so in your reply. If no post is waiting, do nothing and say so.
