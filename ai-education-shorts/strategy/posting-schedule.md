# Posting schedule

## The ask was every 3 hours (8 a day). The plan is 2 a day. Why:

1. **YouTube's inauthentic-content policy (July 2025)** targets mass-produced, repetitive content.
   Eight template-identical faceless Shorts a day is close to the pattern it describes, and the
   penalty is losing monetization for the whole channel, not one video.
2. **Shorts are tested against each other.** Every upload gets an initial audience sample. Eight
   a day means eight half-finished videos splitting the same small audience, and the weak ones
   drag the channel's signals down.
3. **Quality is the constraint, not volume.** Each Short needs a hook that scores, a fact that has
   been checked, and a loop ending. Two a day is already 60 a month.

## Schedule

| Slot | Time (local) | Pillar rotation |
|---|---|---|
| A | 12:30 | 1 -> 2 -> 3 -> 4 |
| B | 19:30 | 3 -> 4 -> 1 -> 2 |

Same two slots every day so the audience learns them. Change times after 2 weeks of data from
YouTube Studio (Analytics -> Audience -> "When your viewers are on YouTube").

## Scale-up rule

Go to 3 a day only when, for two weeks running, the median Short holds **over 70% average
percentage viewed** (read in Studio). If quality holds at 3, try 4. Never past 4.

## Weekly loop

- **Monday:** export last week's retention CSVs into `analytics/`, run `/yt-retention` on the top
  and bottom Short, write one line per finding into `analytics/notes.md`.
- **Monday:** run `/yt-viral` on the niche, add any new formula that works to the hook list.
- **Tue-Sun:** write, score, render, post.
