# 🧇 Waffle Family Christmas 2026

A Kahoot-style Christmas quiz for the TV, made for the Anytime Waffle crew. The TV is the presenter screen: it plays a Christmas fireplace video, then runs the quiz while everyone answers on their phones.

## How to play

1. Open the site on the TV. The fireplace video plays (press **🔊 Sound on** for audio).
2. Pick a quiz: **Very Easy, Easy, Medium, Hard or Extra Hard** (12 questions each). A QR code and a 4-letter game code appear.
3. Everyone scans the QR code with their phone, picks an avatar and colour, and types their name.
4. Press **Let's go!** Questions show on the TV and players tap their answer on their phone.
5. Faster correct answers score more points (500–1000).
   - After **every question**: how many points each person got for that question.
   - After **every 5 questions** (5 and 10) and at the end: the overall leaderboard podium.

TV remote / keyboard: the main button is always focused, so **Enter** moves the game along.

## Sound

- Quiet public-domain carols play in the lobby and on podiums only; none during questions.
- Game-show sound effects are made live in the browser (no audio files): a jingle when someone joins, a fanfare when a question starts, a pop for each answer, ticking for the last 10 seconds, a buzzer when time's up, a chime (or a sad trombone if nobody got it) on the reveal, a drumroll for scores and a fanfare on the podium.
- Toggle them with **🎵 Music on** and **🔔 Sound effects on** (bottom left). Volumes are in `config.js`.

## The questions

Each quiz has 6 Waffler questions (from the group's form) and 6 Christmas questions, including:
- 1 music question (Q11): an official YouTube clip plays blurred on the TV, then un-blurs on the reveal
- 2 visual questions: a photo from `images/` or an emoji puzzle

Questions live in **Supabase** (project `master-general`, table `quiz_questions`, game `waffle-xmas-2026`).
Edit them there and refresh the TV. Columns: `quiz` (1–5), `pos` (1–12), `q`, `answers` (2–4), `correct` (0 = first answer),
`media` (`{"type":"image","src":"images/…"}`, `{"type":"emoji","text":"…"}` or `{"type":"youtube","id":"…","start":0}`) and `time_limit` (seconds, default 20).

If Supabase can't be reached, the TV uses `questions-backup.json`. `questions_src.py` is the script that built both.

## Photos

| File | Question |
|---|---|
| `images/q1-diva.jpg` | Very Easy · Who is this Christmas diva? |
| `images/q2-elf.jpg` | Easy · Which Christmas movie is this from? |
| `images/q2-crooner.jpg` | Easy · Who is this Christmas crooner? |
| `images/q3-grinch.jpg` | Medium · Who's under all that green fur? |
| `images/q3-delta.jpg` | Medium · Tim's "very super incredibly underrated" star |
| `images/q4-dawn.jpg` | Hard · Tim's celebrity hall pass |
| `images/q4-group.jpg` | Hard · Which three Wafflers are missing? (Samar, D'arcy & Pete) |
| `images/q5-madden.jpg` | Extra Hard · Josh's celebrity hall pass |

If a photo is missing, the TV shows a 📷 placeholder instead.

## How it works

- Plain HTML, CSS and JavaScript – no build step. Hosted on Vercel.
- TV and phones talk through Supabase Realtime broadcast. The TV is the host: it keeps scores and sends the game state to phones.
- Settings (Supabase, YouTube video, quiz names, timings) are in `config.js`. Based on [christmas-quiz](https://github.com/thedalycreative/christmas-quiz).
