# AGENTS.md: instructions for OpenAI Codex

This file is for **Codex**, the photo generator of this repo. Claude and Muse follow `PLAYBOOK.md` instead; nothing below applies to them.

Read `PLAYBOOK.md` for context, especially "Photos and logos" and "Who edits what". Your only job here is to create the photos that posts are waiting for.

## When asked to create images

For example "צור תמונות לפוסטים שמחכים" or "create the pending photos".

1. Read `calendar.yaml` and take every entry with `status: needs_assets`.
2. For each one, read `posts/<id>/assets-needed.md`, where `<id>` is the entry's `id`. Its "Photos" section lists one photo per slide: what it shows, a prompt and the spec.
3. Skip any slide whose photo already exists in `posts/<id>/assets/` (`01.jpg`, `01.png` ...), unless Adi asks you to redo it.
4. Generate each missing photo from its prompt with your image generation skill. Vertical (1024x1536 or 4:5), photographic, no text, no logos, no recognizable people. Keep one color palette and one lighting style across all the photos of a post, so they read as one series.
5. Save each one as a JPEG (quality about 90; convert if your tool returns PNG) at `posts/<id>/assets/01.jpg`, `02.jpg` ..., numbered by slide. Nothing else goes in that folder.
6. Work on a new branch `images/<id>` (or `images/<date>` for several posts), commit with the message `codex: <id> photos`, and open a pull request titled `Photos: <id>`. In the description, list each file with its slide title. **Never push to `main`.** Adi reviews the photos in the pull request and approves them by merging.

## Never

- Never edit anything outside `posts/<id>/assets/`: not `calendar.yaml`, not `PLAYBOOK.md`, not captions, not this file.
- Never change a post's status. After Adi merges, Claude picks the photos up and moves the post on.
- Never create, draw or recreate a company logo, even if a prompt seems to ask for one. Logos are official files that Adi adds to `logos/`.
- Never use photos of real people taken from the web.

## If something is unclear

If a post has no `assets-needed.md`, or the file has no "Photos" section, make no images for that post and say so in the pull request description, or in your reply if there is nothing to open.
