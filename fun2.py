from telethon import events
import random
import hashlib
from bot import client

PREFIX = r"\$"  # Dollar sign prefix

# Generate consistent unique index using name
def get_index_from_name(name: str, limit: int) -> int:
    return int(hashlib.md5(name.encode()).hexdigest(), 16) % limit

# 365 unique kinks
kinks = [
    "Bondage", "Roleplay", "Choking", "Whispers", "Spanking", "Public teasing", "Handcuffs", "Blindfolds",
    "Lingerie", "Dom/Sub", "Ice play", "Wax play", "Fantasies", "Dirty talk", "Lip biting", "Hair pulling",
    "Latex", "Toys", "Edging", "Sexting", "Tantric", "Biting", "Massage", "Thigh worship", "Voyeurism",
    "Food play", "Feather play", "Mirror play", "Leather", "Satin", "Lace", "Clothes on", "Rough play",
    "Candlelight", "Moaning", "High heels", "Foot fetish", "Cuffs", "Nipple play", "Slow kisses",
    "Neck kisses", "Scratching", "Pinning down", "Begging", "Praise kink", "Degrading kink", "Temperature play",
    "Under-the-table play", "Librarian kink", "Costume kink", "Uniform kink", "Face sitting", "Leg worship",
    "Boot kink", "Stockings", "Toys in public", "Remote vibrator", "Aftercare", "Breath play", "Corsets",
    "Cross-dressing", "Seduction", "Phone sex", "Jealousy play", "Overstimulation", "Dirty dancing", "Slow strip",
    "Love bites", "Candle wax", "Makeup kink", "Marking kink", "Quickies", "Shower fun", "Mirror sex",
    "Hickeys", "Obey kink", "Tease & Denial", "Underwear fetish", "Elevator play", "Outdoor kink",
    "Tied hands", "Pet play", "Dirty selfies", "Schoolgirl kink", "Sleeping kink", "Morning play",
    "Late night vibes", "Rope bondage", "Playful slaps", "Desk fantasy", "Movie night mischief", "Kissing games",
    "Fake innocence", "Slow undressing", "Suspender kink", "Love letters", "Gaming kink", "Hand kink",
    "Teasing texts", "Silent moans", "Surprise nibbles", "Rough hugs", "Thigh grip", "Lip teasing",
    "Finger sucking", "Cheeky bites", "Tied legs", "Fragrance play", "Mouth play", "Forbidden thoughts",
] 

# 100 unique comments for each category
horny_comments = [f"🔥 Horny Level {i}: Feeling {'mild' if i < 50 else 'wild'} today!" for i in range(1, 101)]
naughty_comments = [f"😈 Naughty Level {i}: {'Barely naughty 😇' if i < 50 else 'Certified menace 🔥'}" for i in range(1, 101)]
bed_comments = [f"🛏️ Bed Score {i}: {'Still learning... 📘' if i < 50 else 'You belong in a movie 🔥'}" for i in range(1, 101)]

# Avoid repeat comments
used_indices = {
    "hornyrate": set(),
    "naughtyrate": set(),
    "bedscore": set(),
}

def get_unique_index(command):
    available = set(range(100)) - used_indices[command]
    if not available:
        used_indices[command] = set()
        available = set(range(100))
    choice = random.choice(list(available))
    used_indices[command].add(choice)
    return choice

# Main score command
@client.on(events.NewMessage(pattern=rf"^{PREFIX}(hornyrate|naughtyrate|bedscore)\s+(.+)$"))
async def fun_rate(event):
    cmd, name = event.pattern_match.groups()
    name = name.strip()
    index = get_unique_index(cmd)

    score = index + 1
    comment = {
        "hornyrate": horny_comments,
        "naughtyrate": naughty_comments,
        "bedscore": bed_comments
    }[cmd][index]

    emoji = {
        "hornyrate": "🔥 Horny Meter",
        "naughtyrate": "😈 Naughty Score",
        "bedscore": "🛏️ Bed Rating"
    }[cmd]

    await event.reply(f"👤 Name: {name}\n{emoji}: {score}%\n{comment}")

# Kink command
@client.on(events.NewMessage(pattern=rf"^{PREFIX}kink\s+(.+)$"))
async def kink_reveal(event):
    name = event.pattern_match.group(1).strip()
    index = get_index_from_name(name.lower(), len(kinks))
    kink = kinks[index]
    await event.reply(f"👤 Name: {name}\n🔞 Secret Kink: {kink}")

# Test command to confirm working
@client.on(events.NewMessage(pattern=rf"^{PREFIX}testfun$"))
async def test_fun2(event):
    await event.reply("✅ fun2.py is active and working!")
