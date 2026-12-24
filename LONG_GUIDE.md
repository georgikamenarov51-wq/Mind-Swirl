# How to make a Mind Swirl long video
Setup, voices, sources, own-material rule and safety limits: as in GUIDE.md. Work on branch `videos`.

- Format: 1920x1080, 30 fps, 6-9 minutes. Keep the file under 95 MB (raise -crf if needed): GitHub and Windsor.ai both stop at 100 MB.
- Topic: one big question with 4-6 connected, well-supported effects, for example "Why you say yes when you mean no". Not a list of old Shorts glued together: new script, new scenes. An effect used in a Short may return only with a deeper story, more detail or a counterexample.
- Script, 900-1300 words: open with a scene and a question in the first 15 seconds; one main character whose story runs through the whole video; each chapter = situation, effect, the real experiment (who, what, result), limits of the evidence, how to use it fairly or resist it; an ending that answers the opening question. Say clearly when a finding is debated. No padding or repeated sentences.
- Picture: a new place or visual idea per chapter, at least 12 different scenes, something changing every 3-5 seconds. Draw charts for real numbers only. Smaller captions near y=980. Chapter title cards.
- Sound: narrator plus character voices; quiet original music that changes with each chapter.
- Render one file per chapter with the same encoder settings, each in its own command under 9 minutes, then join with the concat demuxer. Commit the script early, so work is not lost.
- Thumbnail 1280x720 PNG or JPG under 2 MB: one face, one object, 2-4 huge words, readable at phone size.
- Check stills of every scene before rendering; after joining check length, sound level, sync at the start of each chapter, and a contact sheet.

## Planned questions, in this order (confirm every effect; change a chapter if the evidence is weak)
0. FIRST: How to make your crush like you (what really works) - You and a classmate, from an awkward "hi" to a real conversation. Chapters to check: seeing each other often (mere exposure, Moreland & Beach 1992), people like those who like them (reciprocal liking), asking follow-up questions (Huang et al. 2017), sharing a little more each time (Aron 1997), liking gap (Boothby 2018). Myth chapter: playing hard to get and pickup tricks. End: you can't make anyone like you; you can give them a fair chance to know you, and a no is a no. Sweet, funny, innocent: school-age characters, no kissing, bodies or sexual hints, no jealousy games, pressure, following or lying.
0b. SECOND: Do the worst students get the richest? - class reunion 20 years later: the A student and the troublemaker. Do not claim that bad students get rich: the evidence says the opposite on average. Chapters to check: the famous dropout stories and survivorship bias; higher GPA goes with higher pay (French et al. 2014, about 12% men / 14% women per point); the twist: rule-breaking at 12 went with higher income at 52, while studious pupils got better jobs (Spengler et al. 2015, N=745, Luxembourg, a correlation in one study, reasons unknown); what school does not grade (persistence, people skills, taking sensible risks). End: grades help but do not decide your life. Never tell viewers to skip school. No real celebrities drawn or voiced.
1. Why you say yes when you want to say no - one day in which everyone wants something from you: foot-in-the-door, reciprocity, conformity (Asch), guilt, how to say no kindly.
2. Why some friendships last forever - two kids from first meeting to grown-ups: mere exposure, hours together (Hall), self-disclosure, shared laughter, reaching out again.
3. How shops trick your brain - one trip for milk that ends with a full cart: anchoring, prices ending in 9, free samples, scarcity, defaults.
4. Why you replay embarrassing moments at night - the thing you said in class: spotlight effect, rumination, liking gap, what helps.
5. Can you trust your memory? - viewer plays along with a small crime story: false memories, misinformation effect (Loftus), change blindness.
6. Why nobody helped - a crowded street: bystander effect, what the newer studies and the corrected Kitty Genovese story say, how to ask for help.
