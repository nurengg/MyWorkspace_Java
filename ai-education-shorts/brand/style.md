# Look

- **Canvas:** 1080x1920, 30 fps.
- **Background:** near-black (#0B0B12) with a slow-moving violet/cyan glow, so frames are never static.
- **Text:** Inter Black, white, centered, max 3 lines. One keyword per beat in electric yellow
  (#FFD60A).
- **Progress bar:** 8 px across the top, fills over the video. Tells the viewer it is short, which
  keeps them watching.
- **Safe zone:** nothing important in the bottom 25% or right 12% (YouTube's buttons and caption
  sit there).

# Signature

- Text: `~NM++`
- Position: bottom-right corner, 40 px from the right and bottom edges.
- Inter Bold, 44 px, white at 70% opacity, with a soft shadow.
- On every frame of every video, rendered into the pixels (not an overlay YouTube can strip).
- It sits inside YouTube's button area on mobile, so it reads as a signature, not a headline. That
  is intended.
