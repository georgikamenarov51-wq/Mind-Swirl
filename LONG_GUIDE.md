# How to make a Mind Swirl long video
Setup, voices, sources, own-material rule and safety limits: as in GUIDE.md. Work on branch `videos`.

- Format: 1920x1080, 30 fps, 6-9 minutes. Keep the file under 95 MB (raise -crf if needed): GitHub and Windsor.ai both stop at 100 MB.
- Topic: one big question with 4-6 connected, well-supported effects, for example "Why you say yes when you mean no". Not a list of old Shorts glued together: new script, new scenes. An effect used in a Short may return only with a deeper story, more detail or a counterexample.
- Script, 900-1300 words: open with a scene and a question in the first 15 seconds; the Mind Swirl guy (see GUIDE.md) as main character, whose story runs through the whole video; each chapter = situation, effect, the real experiment (who, what, result), limits of the evidence, how to use it fairly or resist it; an ending that answers the opening question. Say clearly when a finding is debated. No padding or repeated sentences.
- Picture: a new place or visual idea per chapter, at least 12 different scenes, something changing every 3-5 seconds. Draw charts for real numbers only. Smaller captions near y=980. Chapter title cards.
- Sound: narrator plus character voices; quiet original music that changes with each chapter.
- Render one file per chapter with the same encoder settings, each in its own command under 9 minutes, then join with the concat demuxer. Commit the script early, so work is not lost.
- Thumbnail 1280x720 PNG or JPG under 2 MB: one face, one object, 2-4 huge words, readable at phone size.
- Check stills of every scene before rendering; after joining check length, sound level, sync at the start of each chapter, and a contact sheet.

## Planned questions, in this order (confirm every effect; change a chapter if the evidence is weak)
0. DONE on 24 December (long/001-crush.mp4), do not repeat: How to make your crush like you (what really works) [thumbnail ready: long/crush-thumbnail.png; use it if the video explains why "just hi" is not enough] - You and a classmate, from an awkward "hi" to a real conversation. Chapters to check: seeing each other often (mere exposure, Moreland & Beach 1992), people like those who like them (reciprocal liking), asking follow-up questions (Huang et al. 2017), sharing a little more each time (Aron 1997), liking gap (Boothby 2018). Myth chapter: playing hard to get and pickup tricks. End: you can't make anyone like you; you can give them a fair chance to know you, and a no is a no. Sweet, funny, innocent: school-age characters, no kissing, bodies or sexual hints, no jealousy games, pressure, following or lying.
0b. DONE on 26 December (long/003-worst-students.mp4), do not repeat: Do the worst students get the richest? - class reunion 20 years later: the A student and the troublemaker. Do not claim that bad students get rich: the evidence says the opposite on average. Chapters to check: the famous dropout stories and survivorship bias; higher GPA goes with higher pay (French et al. 2014, about 12% men / 14% women per point); the twist: rule-breaking at 12 went with higher income at 52, while studious pupils got better jobs (Spengler et al. 2015, N=745, Luxembourg, a correlation in one study, reasons unknown); what school does not grade (persistence, people skills, taking sensible risks). End: grades help but do not decide your life. Never tell viewers to skip school. No real celebrities drawn or voiced.
1. NEXT (announced at the end of video 3): Why you say yes when you want to say no - one day in which everyone wants something from you: foot-in-the-door, reciprocity, conformity (Asch), guilt, how to say no kindly.
2. Why some friendships last forever - two kids from first meeting to grown-ups: mere exposure, hours together (Hall), self-disclosure, shared laughter, reaching out again.
3. How shops trick your brain - one trip for milk that ends with a full cart: anchoring, prices ending in 9, free samples, scarcity, defaults.
4. Why you replay embarrassing moments at night - the thing you said in class: spotlight effect, rumination, liking gap, what helps.
5. Can you trust your memory? - viewer plays along with a small crime story: false memories, misinformation effect (Loftus), change blindness.
6. Why nobody helped - a crowded street: bystander effect, what the newer studies and the corrected Kitty Genovese story say, how to ask for help.

7. You're not lazy: why you can't start - one evening, one homework page, everything else suddenly interesting. Procrastination and feelings, tiny first steps, planning fallacy, phone nearby, being kind to yourself (Wohl 2010). Good candidate to move up if an N1 Short does well.

8. Why horoscopes feel so true - the Mind Swirl guy opens a fortune tent and everyone says "that's so me". Barnum effect (Forer 1949), confirmation bias, why it feels good, a viewer test with one text for all. Friendly to people who enjoy horoscopes; never mock them.

9. What happens if you stop scrolling for 30 days? - day counter: day 1 panic, day 3 boredom, day 9 the first good idea. Real experiments: Hunt et al. 2018 (about 30 minutes a day), Allcott et al. 2020 (four weeks without Facebook), and what did NOT change. Good for New Year.
10. Why motivation always leaves you (and what stays) - Motivation is a loud guest who parties on Monday and is gone by Thursday; Habit is a quiet flatmate. If-then plans (Gollwitzer 1999), habits took about 66 days on average with a wide range (Lally 2010), tiny first steps. Good for January.
11. You miss half of your life - he walks through a perfect day while watching a film in his head. Mind-wandering in about 47% of moments (Killingsworth & Gilbert 2010); when daydreaming helps.
12. One mean comment beats ten nice ones - a comment follows him home and grows. Negativity bias (Baumeister 2001), rumination, what makes it smaller.
13. Everyone else is happier than you (they're not) - he walks behind the photos of other people. We underrate how often others feel bad, Jordan et al. 2011; social comparison.
14. Is your brain really "fried"? - brain workers after three hours of short videos. What studies say about attention and phones, what is only a myth, a viewer focus test. No scare claims, no "dopamine detox" as fact.

## Fixed date: Sunday 3 January 2027 only (extra video; skip it in the normal order)
B. What really happens to the kids who made fun of you? - You meet your old bully years later. Open with what we all hope ("they'll end up poor"), then the honest surprise. Do not claim that bullies end up poor: Del Bono et al. 2024 (Essex, about 7,000 people born 1970) linked conduct problems at 10, bullying included, to nearly 4% higher pay at 46; Wolke et al. 2013 found pure bullies not worse off after adjusting for background, while victims and those who were both had higher risks. Explain: correlation, small effect, average, not a reward for cruelty. Other chapters to check: why people mock others, what bystanders can do, what protects people who were bullied (one good friend, a trusted adult), why money is the wrong scoreboard. End warm: your life is not decided by them. If it is happening now: tell an adult you trust, it is not your fault. Never say or suggest that victims are doomed; no revenge, no insults about poor people, no violence shown. Thumbnail and title must be a question, not a false promise.

## Main character in the planned videos
The Mind Swirl guy is the one with the crush, the one who meets his old bully, the shopper, the witness. At the class reunion he is a former average student who meets the A student and the troublemaker. In the friendship video he is one of the two kids.

## Job of the long videos: watch time
- They come first: spend most care here. Aim for 8-9 minutes when the story carries it; a tight 6 beats a stretched 9.
- Judge them by average minutes watched, then by views. Before writing, look at Windsor's retention data of earlier long videos (audience_watch_ratio by elapsed_video_time_ratio), find where people left and avoid that. No data yet is normal.
- One open question runs to the end. Change place, pace or type of scene about every 40 s (story, experiment, viewer test, joke, chart). No recap longer than one sentence.
- Ask to subscribe once, after the first strong reveal. The last 15 s name the next long video, with calm space on the right side for YouTube's end screen; no "thanks for watching".
- Titles: what people search or wonder ("How to...", "Why you..."), main words first.

## The first 5 minutes (most care goes here; write and check this part first)
- 0:00-0:03 hook in action. 0:03-0:15 what is at stake and a glimpse of the best later moment. 0:15-0:40 the problem goes wrong in a funny way. No explaining before the viewer cares.
- By 1:00 the first real, useful answer. Then a "but": it works once and fails the next time, which opens the bigger question.
- 1:00-3:00 the strongest experiment of the video, told as a scene in which the viewer guesses the result before it is shown.
- About 2:30 a surprise that changes what the viewer thought. About 3:30 a viewer test or choice with a 3-second countdown. About 4:30 the lowest or funniest point of the story, with the solution still open.
- Every 20-30 s something new: place, joke, sound, close-up, chart, question. Never two explaining scenes in a row. No sentence over 18 words.
- Do not use up everything: the best answer comes in the last quarter, and the viewer is reminded of it once around 3:00.
- Check before rendering: read the script minute by minute and write one line on why someone would stay for the next minute. If there is no good reason, rewrite that minute. Then look at one still every 5 s of the first 5 minutes; if two neighbours look alike, change one.

### Opening of the crush video (a starting point; improve it)
0:00 His swirl spins wildly: "She's walking over. I have four seconds." 0:04 He says "Hi"... then "You too" to a question she never asked. 0:15 Freeze: "Everything I did there was wrong. A study even knows why." 0:25 His brain workers replay the scene like a football match. 1:00 First answer: he asked nothing. Second try: he asks 14 questions in a row, like the police. 1:40 The question experiment; viewer guesses which kind of question works. 2:30 Surprise: follow-up questions, not clever ones. 3:30 Viewer picks the better reply, A or B. 4:30 It finally goes well, until his friend shouts his secret across the hall. He is sure it is over (leads to the liking gap). She may be drawn as any classmate; keep it innocent.

## Working example
long/001/ holds the full code of the crush video: script.py (lines), tts.py (voices), film.py (scenes, characters, sets, captions), music.py (score and effects). Reuse its parts (hall, cafe, lab, brain room, street, Maya, Leo, brain workers, cam, big, say), but write new scenes and new jokes. It ran 5:42; the next ones should be longer only if the story needs it. Paths to the voice model and mind.py must be adapted. Render in 4 parts, two at a time.

## Lessons from short animated films that did well
- Turn a feeling into a character or object (Motivation as a guest, a comment that grows, a rope he cannot let go). One big picture idea per video.
- Titles of 2-7 plain words. Thumbnail: one face with a strong feeling, one object, up to 3 words.
- At least one stretch of 15-20 s without narrator, told by picture, music and sound only.
- Our own line: warm, funny and honest. No "X is killing you", no shame, no sexual topics. Do not copy other channels' titles, scenes or look.

## 3D style (long/002-3d)
Code of the first 3D film: kit.js (toy characters, materials, lights, three.js), film.js (sets and shots), shoot.py (browser filming), comp.py (glow, titles, captions, rendering in parts), music.py, thumb.py. Needs `npm i three`, with three.module.js, three.core.js, RoomEnvironment.js and RoundedBoxGeometry.js copied next to kit.js and their imports changed to './three.module.js'. It rendered 3:12 at 24 fps in about 25 minutes with two processes. Use it only when the owner asks for 3D.
- 3D lessons: when someone runs towards the camera, the street must move away from it (check three frames in a row). A looping street must look the same after one loop length. `muscle(0..1)` makes the character stronger over a story; keep it cartoon-like and clothed, and never promise viewers a body.
