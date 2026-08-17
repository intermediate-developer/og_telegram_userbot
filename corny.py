from telethon import events
import random
import hashlib
from bot import client

PREFIX = r"\$"


# ============================================================
# Generate consistent index from name
# ============================================================

def get_index_from_name(name: str, limit: int) -> int:
    return int(
        hashlib.md5(name.encode()).hexdigest(),
        16
    ) % limit


async def get_display_name(name: str) -> str:

    name = name.strip()

    if not name.startswith("@"):
        return name

    try:
        user = await client.get_entity(name)

        first_name = user.first_name or ""
        last_name = user.last_name or ""

        display_name = f"{first_name} {last_name}".strip()

        # If Telegram account has no name
        if display_name:
            return display_name

        # Fallback
        return name

    except Exception:
        # Username couldn't be found
        return name


# ============================================================
# Kinks
# ============================================================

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


# ============================================================
# Comments
# ============================================================

horny_comments = [
    f"🔥 horny Level {i}: "
    f"Feeling {'mild' if i < 50 else 'wild'} today!"
    for i in range(1, 101)
]

naughty_comments = [
    f"😈 naughty Level {i}: "
    f"{'Barely naughty 😇' if i < 50 else 'Certified menace 🔥'}"
    for i in range(1, 101)
]

bed_comments = [
    f"🛏️ bed Score {i}: "
    f"{'Still learning... 📘' if i < 50 else 'You belong in a movie 🔥'}"
    for i in range(1, 101)
]


# ============================================================
# Avoid repeat comments
# ============================================================

used_indices = {
    "hornyrate": set(),
    "naughtyrate": set(),
    "bedscore": set(),
}


def get_unique_index(command):

    available = (
        set(range(100))
        - used_indices[command]
    )

    if not available:
        used_indices[command] = set()
        available = set(range(100))

    choice = random.choice(
        list(available)
    )

    used_indices[command].add(choice)

    return choice


# ============================================================
# Main score command
# ============================================================

@client.on(
    events.NewMessage(
        pattern=rf"^{PREFIX}(hornyrate|naughtyrate|bedscore)\s+(.+)$"
    )
)
async def fun_rate(event):

    cmd, name = event.pattern_match.groups()

    name = name.strip()

    # Convert @username -> actual Telegram name
    display_name = await get_display_name(name)

    index = get_unique_index(cmd)

    score = index + 1

    comment = {
        "hornyrate": horny_comments,
        "naughtyrate": naughty_comments,
        "bedscore": bed_comments
    }[cmd][index]

    emoji = {
        "hornyrate": "🔥 horny Meter",
        "naughtyrate": "😈 naughty Score",
        "bedscore": "🛏️ bed Rating"
    }[cmd]

    await event.reply(
        f"👤 Name: {display_name}\n"
        f"{emoji}: {score}%\n"
        f"{comment}"
    )


# ============================================================
# Kink command
# ============================================================

@client.on(
    events.NewMessage(
        pattern=rf"^{PREFIX}kink\s+(.+)$"
    )
)
async def kink_reveal(event):

    name = event.pattern_match.group(1).strip()

    # Convert @username -> actual Telegram name
    display_name = await get_display_name(name)

    index = get_index_from_name(
        display_name.lower(),
        len(kinks)
    )

    kink = kinks[index]

    await event.reply(
        f"👤 Name: {display_name}\n"
        f"🔞 Secret Kink: {kink}"
    )


# ============================================================
# Test command
# ============================================================

@client.on(
    events.NewMessage(
        pattern=rf"^{PREFIX}testfun$"
    )
)
async def test_fun2(event):

    await event.reply(
        "✅ fun2.py is active and working!"
    )
