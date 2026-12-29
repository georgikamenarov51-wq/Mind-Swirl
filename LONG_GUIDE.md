# How to make a Shape Shakeout long video
Three a week (Tuesday, Thursday, Saturday). Honesty, look, sound and own-material rules: as in GUIDE.md. Still no voice; short on-screen text tells the story.

- 1920x1080, 30 fps, 5-8 minutes, under 95 MB. Never pad: a tight 5 minutes beats a slow 8.
- Not Shorts glued together. One competition with a story that runs to the end: characters keep a score, a rank or a rivalry, and the last minute decides it.
- 5-8 rounds, each with a DIFFERENT game, arena and camera. Something changes every 5-10 seconds. Show the standings between rounds for 4 seconds at most.
- 0:00-0:03 action and the question. By 0:15 the viewer has picked a favourite and knows the prize. Tease the strangest later round once. Make late rounds worth more, so that a comeback is possible, and show that rule at the start.
- The whole competition is really simulated and never fixed. Play it many times without drawing (300 or more) and end with who usually wins. The shown one may be chosen for pacing.
- Sound: original music that changes each round, collision notes, a tense stretch before the final, about -14 LUFS.
- Render one file per round with the same encoder settings, each command under 9 minutes, then join with the concat demuxer. Commit the code early.
- Check stills of every round before rendering, and length, sound and a contact sheet after.
- Thumbnail 1280x720 PNG: one big worried shape, one danger, 2-4 huge words, readable at phone size, nothing important bottom right. It must show something that really happens. Example code: scripts/001/brand.py.

## Topics, in this order (skip those in LONG_POSTED.md; afterwards invent new ones)
1. The Shape Olympics: 6 shapes, 7 events, one champion.
2. 64 marbles, 6 deadly levels, 1 survivor.
3. The Great Marble Race: a full season of 6 tracks with points.
4. Can one tiny ball climb 50 floors?
5. Shape World Cup: 16 teams, groups and knockout, goals by physics.
6. Evolution: the shape that survives has children; what does generation 100 look like?
7. 1,000 balls against 10 traps: which trap stops the most?
8. Colour war: 4 colours fight over one map until one owns it.
9. The impossible maze: 5 ways to search it, which one gets out first?
10. Tower defence: how long can one square hold the line?
11. Gravity changes every 30 seconds: who adapts?
12. The unlucky shape: can the triangle ever win? (it was last in video 1)
