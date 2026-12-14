# Content plan

## Positioning

One promise per video: **"In 30 seconds you'll understand one thing about AI that most people
using it don't."** Not news, not tool lists, not hype. Explainers age slowly, so a Short that works
keeps getting recommended for months; news Shorts are dead in a week.

## The viewer

Someone who uses ChatGPT or similar a few times a week, has never read how it works, and
suspects they are using it badly. The emotional trigger is mild embarrassment ("I didn't know
that") followed by a fix they can use today.

## Four pillars (rotate in this order)

| # | Pillar | What it does for the viewer | Example |
|---|---|---|---|
| 1 | **How it actually works** | Removes the magic | AI predicts the next word |
| 2 | **Why it fails** | Makes them feel smart, not fooled | Hallucination, tokens |
| 3 | **Use it better** | A fix they can try in 10 seconds | Make it ask you questions first |
| 4 | **Spot the fake** | Protects them | How image generators start from noise |

## Structure of every Short (20-35 s)

1. **Hook (0-3 s):** a claim about *them* with a cost attached. Scored with
   `.claude/skills/yt-script/hookscore.py`; nothing under 45 ships.
2. **Open loop (3-6 s):** "here's what's actually happening."
3. **Payoff (6-25 s):** 3-5 beats, one idea per screen, one highlighted word per beat.
4. **Fix / takeaway (last 5 s):** something they can do today.
5. **Loop line:** the last screen echoes the first, so a rewatch feels seamless (rewatches count
   toward Shorts performance).

## Rules

- **Never invent a number, study or quote.** If a figure would help and we don't have a source,
  the line goes without it.
- **No "AI will replace you" fear-bait.** It gets clicks and kills trust and comment quality.
- **One idea per Short.** A second idea is a second Short.
- **Hook claims must be true for current models.** AI changes fast: re-check old scripts before
  reposting anything.

## The first batch (in `scripts/ready/`)

| File | Pillar | Hook | Score |
|---|---|---|---|
| 01-ai-lies | Why it fails | Your AI just lied to you with total confidence. Here's why it can't stop. | 56 |
| 02-next-word | How it works | You think AI understands you. It's guessing your next word. | 44 |
| 03-ask-first | Use it better | Stop typing questions into ChatGPT. You're getting the worst version of every answer. | 45 |
| 04-static | Spot the fake | Every AI image you've seen started as static. | 44 |
| 05-tokens | Why it fails | AI doesn't read your words. It reads chunks. | - |
| 06-temperature | How it works | You're using AI on the boring setting and don't know the dial exists. | 40 |

Scores are the pack's heuristic: a reason to look again, not a prediction.
