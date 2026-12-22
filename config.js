// Questions are read from the quiz_questions table (read-only for the public).
// Supabase Realtime passes live messages between the TV and phones. The publishable key is safe to be public.
window.QUIZ_CONFIG = {
  supabaseUrl: "https://lnhcwzcbdrawobiejhat.supabase.co",
  supabaseKey: "sb_publishable_3ekrc9PoWwnsCvS3mVB8qg__bJmKkkv",
  youtubeId: "oNR92EcXqbA",
  gameId: "waffle-xmas-2026", // rows in the quiz_questions table (Supabase project master-general)
  quizNames: ["Quiz One (Very Easy)", "Quiz Two (Easy)", "Quiz Three (Medium)", "Quiz Four (Hard)", "Quiz Five (Extra Hard)"],
  timeLimit: 20, // seconds per question unless the question sets its own
  channelPrefix: "waffle-xmas-",
  podiumEvery: 5, // show the podium after every 5th question
  // Auto-advance timings (seconds). Every screen also has a button to skip ahead.
  autoRevealSeconds: 5,   // answer revealed -> leaderboard
  autoScoresSeconds: 6,   // leaderboard -> next question
  autoPodiumSeconds: 20,  // podium -> next question
  // Background music: public-domain carols by US military bands (see CREDITS.md).
  musicVolume: 0.3,   // carols: quiet in the lobby and on podiums, off during questions
  sfxVolume: 0.6,     // game-show sound effects (made in the browser)
  music: ["audio/bg-hark-the-herald.mp3", "audio/bg-fum-fum-fum.mp3", "audio/bg-angels-we-have-heard.mp3"],
};

// Avatars players can pick when they join.
window.AVATARS = [
  { e: "🎅", n: "Santa" },
  { e: "🤶", n: "Mrs Claus" },
  { e: "🧝", n: "Elf" },
  { e: "🦌", n: "Reindeer" },
  { e: "⛄", n: "Snowman" },
  { e: "🍪", n: "Gingerbread" },
  { e: "🐧", n: "Penguin" },
  { e: "🎄", n: "Tree" },
  { e: "👼", n: "Angel" },
  { e: "🧇", n: "Waffle" },
  { e: "🐨", n: "Koala" },
  { e: "🦘", n: "Kangaroo" },
  { e: "🎁", n: "Present" },
];

// Player colours – each one can only be taken by one player.
window.COLOURS = [
  { c: "#e21b3c", n: "Red" },
  { c: "#1368ce", n: "Blue" },
  { c: "#26890c", n: "Green" },
  { c: "#d89e00", n: "Gold" },
  { c: "#864cbf", n: "Purple" },
  { c: "#e84393", n: "Pink" },
  { c: "#f0700a", n: "Orange" },
  { c: "#0aa3a3", n: "Teal" },
];
