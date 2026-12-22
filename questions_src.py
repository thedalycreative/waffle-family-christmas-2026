# Source of truth for the Waffle Family Christmas 2026 questions.
# Each entry: (category, question, correct answer, [wrong answers], media or None, time or None)
# Answers are shuffled with a fixed seed so the right answer isn't always in the same spot.
import json, random

W, X = "waffler", "christmas"
yt = lambda i, s=0: {"type": "youtube", "id": i, "start": s}
emoji = lambda e: {"type": "emoji", "text": e}
photo = lambda f, alt, **kw: {"type": "image", "src": f"images/{f}", "alt": alt, **kw}

QUIZZES = [
 # 1 Very Easy (warm-up)
 [
  (W, "What's Josh's nickname?", "Eggy", ["Joshy", "Jazza", "J-Dog"], None, None),
  (X, "Which Christmas movie has the line 'Keep the change, ya filthy animal'?", "Home Alone", ["Elf", "The Grinch", "Jingle All the Way"], None, None),
  (W, "Which Waffler wants spicy fried chicken on their waffle?", "Lisa", ["Josh", "Samar", "D'arcy"], None, None),
  (X, "🎬 Which Christmas song is this?", "Frosty the Snowman", ["Let It Snow", "Winter Wonderland", "Jingle Bells"], emoji("☃️ 🎩 ✨"), None),
  (W, "What is Zanna's drag name?", "Gayleen Lands", ["Victoria Parks", "Charlamaine Monroe", "Mike Hunt"], None, None),
  (X, "On the second day of Christmas, my true love gave to me…", "Two turtle doves", ["Two French hens", "Two calling birds", "Two gold rings"], None, None),
  (W, "📸 New Waffler alert! Who is this?", "Pete", ["Liam", "Boy", "D'arcy"], photo("q1-pete.jpg", "Say hi!"), 25),
  (X, "📸 Who is this Christmas diva?", "Mariah Carey", ["Kylie Minogue", "Celine Dion", "Whitney Houston"], photo("q1-diva.jpg", "The queen of Christmas"), 25),
  (W, "Which player is a parent… of three?", "Liam", ["Josh", "Lisa", "D'arcy"], None, None),
  (X, "📸 What's this, zoomed right in?", "A candy cane", ["A barber's pole", "A peppermint rock", "Tinsel"], photo("q1-zoom.jpg", "Zoomed in", zoom=2.6, origin="28% 55%"), 25),
  (X, "🎵 Listen! What's this Christmas song called?", "Feliz Navidad", ["Jingle Bells", "Silent Night", "Let It Snow"], yt("N8NcQzMQN_U", 0), 25),
  (W, "What's Harriet's karaoke song?", "It's My Life", ["Livin' on a Prayer", "Since U Been Gone", "Mr. Brightside"], None, None),
 ],
 # 2 Easy
 [
  (W, "What is Tim's drag name?", "Victoria Parks", ["Gayleen Lands", "Charlamaine Monroe", "The Lesbanese"], None, None),
  (X, "What's the name of the snowman in Frozen?", "Olaf", ["Sven", "Kristoff", "Frosty"], None, None),
  (W, "Whose drag name is Mike Hunt?", "Lisa", ["Boy", "Josh", "D'arcy"], None, None),
  (X, "📸 Which Christmas movie is this from?", "Elf", ["The Santa Clause", "Jingle All the Way", "Fred Claus"], photo("q2-elf.jpg", "SANTA! I know him!"), 25),
  (W, "What's Tim's favourite movie?", "Moulin Rouge", ["Mamma Mia", "The Greatest Showman", "Love Actually"], None, None),
  (X, "📸 The gayest thing in the freezer. Which Aussie ice cream is this?", "Golden Gaytime", ["Paddle Pop", "Splice", "Bubble O' Bill"], photo("q2-gaytime.jpg", "Bitten", zoom=1.6, origin="55% 60%"), 25),
  (W, "📸 That's Boy… but whose dog is he cuddling?", "Samar & Zanna's", ["Boy & Lisa's", "Tim & D'arcy's", "Josh & Pete's"], photo("q2-buttons.jpg", "Buttons!"), 25),
  (X, "📸 Who is this Christmas crooner?", "Michael Bublé", ["Harry Connick Jr.", "Josh Groban", "Bing Crosby"], photo("q2-crooner.jpg", "Every December, he thaws out"), 25),
  (W, "Who was the voice of our Quiz Room trivia night?", "Liam", ["Tim", "Pete", "Boy"], None, None),
  (X, "What's the big Christmas Eve carols concert in Melbourne called?", "Carols by Candlelight", ["Carols in the Domain", "Christmas in the Park", "Carols on the Yarra"], None, None),
  (X, "🎵 Listen! What's this Christmas song called?", "Jingle Bell Rock", ["Rockin' Around the Christmas Tree", "Run Rudolph Run", "Santa Claus Is Comin' to Town"], yt("ZnDmmiiFSUU", 0), 25),
  (W, "What's Harriet's go-to drink?", "Ginger beer", ["Red wine", "CC and dry", "Mezcal Negroni"], None, None),
 ],
 # 3 Medium
 [
  (W, "What's Josh's karaoke song?", "Stacy's Mom", ["Tequila", "It's My Life", "Spellbound"], None, None),
  (X, "In 'The Twelve Days of Christmas', how many lords are a-leaping?", "Ten", ["Eight", "Nine", "Eleven"], None, None),
  (W, "Whose drag name is The Lesbanese?", "Samar", ["Zanna", "Harriet", "Lisa"], None, None),
  (X, "📸 Who's under all that green fur?", "Jim Carrey", ["Steve Carell", "Will Ferrell", "Robin Williams"], photo("q3-grinch.jpg", "You're a mean one…"), 25),
  (W, "Which Waffler's go-to drink is a 'Skinny Bitch' (vodka soda)?", "Josh", ["Lisa", "Zanna", "D'arcy"], None, None),
  (X, "📸 Which Christmas movie is this scene from?", "Love Actually", ["The Holiday", "Last Christmas", "Notting Hill"], photo("q3-loveactually.jpg", "To me, you are perfect"), 25),
  (W, "What is Lisa's hill to die on?", "Vesuvius", ["Kings Park", "Bluff Knoll", "Mount Kosciuszko"], None, None),
  (X, "📸 Tim swears she's 'very super incredibly underrated'. Who is she?", "Delta Goodrem", ["Kylie Minogue", "Missy Higgins", "Natalie Imbruglia"], photo("q3-delta.jpg", "Tim's hill to die on"), 25),
  (W, "Which celebrity would Samar leave the group for?", "Michelle Pfeiffer", ["Nicole Kidman", "Cate Blanchett", "Julia Roberts"], None, None),
  (X, "In Elf, what does Buddy pour all over his spaghetti?", "Maple syrup", ["Chocolate sauce", "Custard", "Gravy"], None, None),
  (X, "🎵 Listen! Who sings this Christmas hit?", "Elton John", ["Rod Stewart", "David Bowie", "Freddie Mercury"], yt("IbRtGMm96F8", 0), 25),
  (W, "What waffle topping did Tim pick?", "Ginger Nut", ["Nutella", "Maple syrup", "Ice cream"], None, None),
 ],
 # 4 Hard
 [
  (W, "What is Lisa's middle name?", "Marie", ["Louise", "Jane", "Rose"], None, None),
  (X, "Including Marley, how many ghosts visit Scrooge in A Christmas Carol?", "Four", ["Three", "Five", "Two"], None, None),
  (W, "Josh's very first interaction with Zanna involved…", "Throwing eggs at people", ["A karaoke duet", "Sharing an Uber", "A Bunnings sausage sizzle"], None, None),
  (X, "🎬 Which Christmas movie is this?", "The Polar Express", ["Arthur Christmas", "The Santa Clause", "Klaus"], emoji("🚂 🔔 ❄️ 🎫"), None),
  (W, "📸 Liam won Best Actor at a Nordic film festival for this role. Which film is it?", "Greenfield", ["Council", "Hounds of Love", "Wolf Creek"], photo("q4-liam.jpg", "Award-winning Liam"), 25),
  (X, "In Iceland, how many mischievous Yule Lads visit before Christmas?", "13", ["7", "9", "12"], None, None),
  (W, "What's Samar's favourite dish?", "Mloukhiyeh", ["Kibbeh", "Tabbouleh", "Shish tawook"], None, None),
  (X, "📸 Tim would leave the group for her. Who is she?", "Dawn French", ["Jennifer Saunders", "Miriam Margolyes", "Julie Walters"], photo("q4-dawn.jpg", "Tim's celebrity hall pass"), 25),
  (W, "📸 Which of these Wafflers is missing from this Christmas photo?", "Samar", ["Zanna", "Harriet", "Lisa"], photo("q4-group.jpg", "Waffle family Christmas card"), 30),
  (X, "📸 What's this Aussie Christmas slice called?", "White Christmas", ["Rocky Road", "Hedgehog", "Chocolate Crackles"], photo("q4-whitexmas.jpg", "Christmas slice"), 25),
  (X, "🎵 Listen! Who sings this Christmas classic?", "Slade", ["Wizzard", "T. Rex", "Sweet"], yt("PTslBTBl1X8", 0), 25),
  (W, "Josh's hill to die on is…", "Incompetence is forgivable, no accountability isn't", ["Pineapple belongs on pizza", "Socks with sandals are fine", "Tabs beat spaces"], None, None),
 ],
 # 5 Extra Hard
 [
  (W, "What is Harriet's middle name?", "Lucie", ["Louise", "Lily", "Lauren"], None, None),
  (X, "What does the 'X' in 'Xmas' come from?", "The Greek letter Chi", ["A kiss", "The Roman numeral ten", "A Victorian typo"], None, None),
  (W, "What is D'arcy's middle name?", "James", ["John", "Michael", "Patrick"], None, None),
  (X, "🎬 Which Christmas movie is this?", "National Lampoon's Christmas Vacation", ["The Family Stone", "Deck the Halls", "Four Christmases"], emoji("👨‍👩‍👧‍👦 🏠 💡💡💡 ⚡ 🐿️"), None),
  (W, "Tim's dog day crew: Harriet, Duke, Lola, Bear and…", "Dafodil", ["Buttons", "Biscuit", "Max"], None, None),
  (X, "Which Christmas song is often said to have been written for Thanksgiving?", "Jingle Bells", ["Silent Night", "White Christmas", "Deck the Halls"], None, None),
  (W, "📸 Where was this Waffle photo taken?", "Lisa's parents' place", ["Harriet's place", "Josh & Pete's place", "Tim's mum's place"], photo("q5-where.jpg", "Waffle selfie"), 25),
  (X, "📸 Josh would leave the group for this man. Who is he?", "Richard Madden", ["Richard Armitage", "Tom Hughes", "Aidan Turner"], photo("q5-madden.jpg", "Josh's celebrity hall pass"), 25),
  (W, "What did Liam once unwrap for Christmas?", "A Fleshlight", ["A Furby", "A ThighMaster", "A Snuggie"], None, None),
  (X, "In Home Alone 2, which New York hotel does Kevin stay at?", "The Plaza", ["The Waldorf Astoria", "The Ritz-Carlton", "The Four Seasons"], None, None),
  (X, "🎵 Listen! Who sings this Christmas song?", "The Waitresses", ["The Go-Go's", "Blondie", "The Pretenders"], yt("ZYE7UJSA7k0", 0), 25),
  (W, "Where did Lisa first introduce herself to Tim?", "The Court", ["The Bird", "Connections", "Northbridge Brewing Co"], None, None),
 ],
]

def build():
    rng = random.Random(2026)
    rows = []
    for qn, quiz in enumerate(QUIZZES, 1):
        assert len(quiz) == 12 and sum(c == W for c, *_ in quiz) == 6, qn
        for pos, (cat, q, right, wrong, media, t) in enumerate(quiz, 1):
            opts = [right] + wrong
            rng.shuffle(opts)
            rows.append({"quiz": qn, "pos": pos, "category": cat, "q": q, "a": opts, "c": opts.index(right), "media": media, "time": t})
    return rows

if __name__ == "__main__":
    print(json.dumps(build(), ensure_ascii=False, indent=1))
