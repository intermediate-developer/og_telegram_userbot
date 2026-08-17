from telethon import events
from permission import is_owner
from bot import client
import random
import re


# 🔥 Full Roast Database
ROASTS = list(set([
    "Tere jaise logon ke liye toh mirror bhi 'Error 404: Face Not Found' bolta hai.",
    "Tera face dekh ke toh Google bhi confuse ho gaya, bola: 'Search or Destroy?'",
    "Tere jokes se zyada toh electricity ke bill mein shock hota hai.",
    "Teri aukaat toh utni bhi nahi jitni shampoo ke free sachet ki hoti hai.",
    "Tere dimaag ka processor toh Windows 98 se bhi slow hai.",
    "Tujhse baat karne se accha toh silent mode mein baith jau.",
    "Tere profile pic dekh ke toh FaceApp bhi suicide kar le.",
    "Tujhe dekhke lagta hai evolution reverse gear mein chali gayi.",
    "Tere vibes toh unpadh WhatsApp aunty se bhi bekaar hain.",
    "Tere jaise logo se toh shadow bhi chhod ke bhaag jaaye.",
    "Tujhse zyada toh ceiling fan mein rotation hai, kam se kam useful toh hai.",
    "Tere jaise logo se toh captcha bhi ghabra jaata hai.",
    "Tu itna fake hai, teri DNA bhi Photoshop mein bani hai.",
    "Tere logic se better toh KRK ka movie review hota hai.",
    "Teri baatein sunke toh WiFi signal bhi mute ho jaata hai.",
    "Tujhse debate karne se accha toh wall se baat kar loon.",
    "Tere sense of humor se zyada toh coffin mein fun hota hai.",
    "Tere ideas pe toh YouTube ne bhi copyright claim daal diya.",
    "Tera confidence toh road ke gutter ka bhi nahi hai.",
    "Tere hairstyle se zyada toh error messages mein sense hota hai.",
    "Tere jokes toh dad-jokes ko bhi cringe de dete hain.",
    "Tu roast hone ka full-time employee hai.",
    "Tujhse baat karke toh ChatGPT bhi hang ho gaya.",
    "Tere jaise ko toh Google bhi search result se hata de.",
    "Tu error message ka biological version hai."
    # ➕ Add more roasts here
]))

used_roasts = set()
active_targets = {}

# 🎲 Random Roast without Immediate Repeats
def get_random_roast():
    global used_roasts
    if len(used_roasts) == len(ROASTS):
        used_roasts.clear()
    available = list(set(ROASTS) - used_roasts)
    roast = random.choice(available)
    used_roasts.add(roast)
    return roast

# 🔥 Command: $roast, $roast 5, $roast @user 10
@client.on(events.NewMessage(pattern=r'^\$roast(?:\s+(.*))?$'))
async def roast_command(event):
    if not is_owner(event):
        return

    args = event.pattern_match.group(1)
    if not args:
        if event.is_reply:
            replied = await event.get_reply_message()
            active_targets[replied.sender_id] = True
            await event.reply(f"😈 Auto-roasting started for {replied.sender_id}.")
        else:
            await event.reply("⚠️ Reply to user or pass username to roast.")
        return

    args = args.strip()
    if args.isdigit():
        count = int(args)
        for _ in range(min(count, 50)):
            await event.respond(get_random_roast())
        return

    user_count = re.match(r'^@?(\w+)\s+(\d+)$', args)
    if user_count:
        username, count = user_count.groups()
        count = int(count)
        if count > 50:
            return await event.reply("⚠️ Limit 50 gali at once.")
        for _ in range(count):
            await event.respond(f"@{username} {get_random_roast()}")
        return

    if args.startswith("@"):
        try:
            user = await client.get_entity(args)
            active_targets[user.id] = True
            await event.reply(f"🔥 Roasting started for @{args}!")
        except:
            await event.reply("❌ Invalid username.")

# ❌ Command: $unroast or reply
@client.on(events.NewMessage(pattern=r'^\$unroast(?:\s+(.*))?$'))
async def unroast_command(event):
    if not is_owner(event):
        return

    args = event.pattern_match.group(1)
    if event.is_reply:
        replied = await event.get_reply_message()
        if replied.sender_id in active_targets:
            del active_targets[replied.sender_id]
            await event.reply("✅ Roasting stopped.")
        else:
            await event.reply("⚠️ User is not being roasted.")
        return

    if args and args.startswith("@"):
        try:
            user = await client.get_entity(args)
            if user.id in active_targets:
                del active_targets[user.id]
                await event.reply(f"✅ Roasting stopped for @{args}.")
            else:
                await event.reply("⚠️ This user is not in roast memory.")
        except:
            await event.reply("❌ Invalid username.")

# 🔁 Auto-Roast on Message
@client.on(events.NewMessage())
async def auto_roast_check(event):
    if event.sender_id in active_targets and not is_owner(event):
        await event.reply(get_random_roast())
