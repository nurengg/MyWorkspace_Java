# AI Education Shorts - faceless channel kit

Faceless, 20-35 second vertical Shorts that teach one AI idea each. Every video carries the
signature `~NM++` in the bottom-right corner.

## Folder map

```
ai-education-shorts/
  strategy/        what we make and why: pillars, series, schedule, rules
  brand/           look and signature spec
  scripts/ready/   scripts waiting to be rendered (one JSON per Short)
  scripts/published/  scripts moved here after upload, with the video URL added
  render/          render_short.py: script JSON -> 1080x1920 MP4
  queue/           rendered MP4s + upload metadata, ready to post (MP4s are not committed)
  output/          scratch renders (not committed)
  analytics/       retention CSVs and notes, read with /yt-retention
```

## Make a Short

```bash
python3 render/render_short.py scripts/ready/01-ai-lies.json queue/
```

Output: `queue/01-ai-lies.mp4` (1080x1920, 30 fps, H.264) and `queue/01-ai-lies.txt` (title,
description and hashtags to paste at upload).

Needs Python 3 with Pillow, and ffmpeg.

## Upload

Uploading is manual for now: nothing in this kit has access to the channel. Open YouTube Studio
or the YouTube app, upload the MP4 as a Short, paste the `.txt` contents, and **add a track from
YouTube's audio library in the Shorts editor** (the renders are silent on purpose: library music
is licensed for Shorts, anything else risks a claim). Then move the script JSON into
`scripts/published/` and add the URL.

See `strategy/posting-schedule.md` for why the schedule is not every 3 hours.
