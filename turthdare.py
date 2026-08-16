from telethon import events
from bot import client  # Match your import style
import random

PREFIX = r"\$"  # Regex-safe prefix

# 🎯 Truth questions for boys and girls
truth_boys = [
    "What’s the most embarrassing thing you’ve done at school?",
    "Have you ever had a secret crush on a teacher?",
    "Have you ever lied to your best friend?",
    "Which classmate annoys you the most?",
    "Have you ever peeked at someone’s exam paper?",
    "What’s your weirdest habit?",
    "Have you ever blamed someone else for your mistake?",
    "What’s something you’re afraid of but won’t admit?",
    "Have you ever had a silly nickname?",
    "What’s one lie you’ve told your parents recently?",
    "Have you ever laughed at a serious moment?",
    "What’s your guilty pleasure TV show?",
    "If you had a superpower, what would you do first?",
    "What's one thing you’re hiding from your teachers?",
    "Do you ever pretend to be sick to skip school?",
    "What’s your most used emoji while texting?",
    "Have you ever stalked someone on social media?",
    "What's your most cringey photo?",
    "Have you ever copied homework and got caught?",
    "Which superhero do you secretly want to be?"
]

truth_girls = [
    "Who was your first crush in school?",
    "Have you ever sung in front of the mirror?",
    "What's your funniest fashion fail?",
    "Have you ever had a diary? What's in it?",
    "What's one thing you wish your parents never knew?",
    "Have you ever cheated in a game and hid it?",
    "What’s your biggest fear?",
    "Who do you secretly admire in your class?",
    "Have you ever cried over a TV show?",
    "What’s your go-to song in the shower?",
    "Have you ever prank-called someone?",
    "What's your favorite rom-com movie?",
    "Have you ever lied to your best friend?",
    "What’s one thing you love but act like you don’t?",
    "Have you ever kept a secret from your bestie?",
    "What’s the most embarrassing thing on your phone?",
    "If you could switch lives with anyone, who would it be?",
    "Have you ever been jealous of a friend?",
    "Who is your dream celebrity date?",
    "What's your biggest school memory?"
]

# 🔥 Dare tasks for boys and girls
dare_boys = [
    "Act like your favorite cartoon character for 30 seconds.",
    "Sing your favorite song out loud right now.",
    "Do 10 push-ups in front of everyone.",
    "Speak without using the letter 'A' for 1 minute.",
    "Imitate your teacher for 30 seconds.",
    "Say the alphabet backward as fast as you can.",
    "Tell a joke—even if it’s terrible!",
    "Pretend to be a robot and walk around.",
    "Make the weirdest face you can.",
    "Do your best superhero pose and hold it for 10 seconds.",
    "Roast yourself in 3 lines.",
    "Talk like a girl for 30 seconds.",
    "Eat something spicy (if available).",
    "Balance a book on your head for 15 seconds.",
    "Act like a Bollywood hero proposing to someone.",
    "Speak like a grandpa giving life advice.",
    "Do a moonwalk (or try it).",
    "Clap your hands 20 times and spin.",
    "Whistle a tune loudly.",
    "Draw something silly and show it."
]

dare_girls = [
    "Dance like no one’s watching—for 30 seconds!",
    "Sing your favorite song like an opera singer.",
    "Imitate your favorite actress.",
    "Say a tongue-twister 3 times fast.",
    "Walk like a model across the room.",
    "Talk using only emojis (describe it).",
    "Compliment everyone in the room.",
    "Act like a baby for 15 seconds.",
    "Draw a cat with your eyes closed.",
    "Pretend you just won an Oscar!",
    "Do 10 jumping jacks while smiling.",
    "Act like a dramatic soap opera star.",
    "Say something sweet to your crush (imaginary or real).",
    "Share one school memory with actions.",
    "Pose like a superhero for 10 seconds.",
    "Do a dramatic hair flip and walk away.",
    "Sing ABC backward.",
    "Roast yourself in 2 lines.",
    "Make a silly noise for 5 seconds.",
    "Tell a fake gossip story dramatically."
]

# 🎮 Main Command Handler
@client.on(events.NewMessage(pattern=rf"^{PREFIX}(truth|dare)(?: (boys|girls))?$"))
async def truth_dare_handler(event):
    cmd = event.pattern_match.group(1).lower()
    gender = (event.pattern_match.group(2) or "boys").lower()

    if cmd == "truth":
        question = random.choice(truth_boys if gender == "boys" else truth_girls)
        await event.reply(f"🎯 **Truth for {gender.title()}**:\n`{question}`")
    else:
        task = random.choice(dare_boys if gender == "boys" else dare_girls)
        await event.reply(f"🔥 **Dare for {gender.title()}**:\n`{task}`")
