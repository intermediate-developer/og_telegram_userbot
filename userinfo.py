from telethon import events, functions
from telethon.tl.types import UserStatusOnline, UserStatusOffline, UserStatusRecently
from datetime import datetime
from bot import client

import humanize

PREFIX = r"\$"  # Your prefix — $ping, $whois, etc.

def format_last_seen(status):
    if isinstance(status, UserStatusOnline):
        return "🟢 Online"
    elif isinstance(status, UserStatusOffline):
        last = status.was_online
        return f"🔴 Last seen: {humanize.naturaltime(datetime.now() - last)}"
    elif isinstance(status, UserStatusRecently):
        return "🟡 Last seen recently"
    return "❓ Unknown"

@client.on(events.NewMessage(pattern=rf"^{PREFIX}whois(?:\s+.+)?$"))
async def whois_handler(event):
   
        

    msg = await event.reply("🔍 Fetching detailed user info...")

    try:
        # --- Get Target User ---
        user = None
        if event.is_reply:
            replied = await event.get_reply_message()
            user = await event.client.get_entity(replied.sender_id)
        else:
            args = event.raw_text.split(maxsplit=1)
            if len(args) < 2:
                return await msg.edit("⚠️ Mention a username, user ID, or reply to a user.")
            user = await event.client.get_entity(args[1])

        # --- Fetch Extra Info ---
        full = await client(functions.users.GetFullUserRequest(user.id))
        profile_photos = await client(functions.photos.GetUserPhotosRequest(
            user.id, offset=0, max_id=0, limit=1
        ))
        pic_count = len(profile_photos.photos)
        common = await client(functions.messages.GetCommonChatsRequest(
            user_id=user.id, max_id=0, limit=100
        ))

        # --- Basic Info ---
        name = f"{user.first_name or ''} {user.last_name or ''}".strip()
        username = f"@{user.username}" if user.username else "❌ Not Set"
        user_id = user.id
        link = f"[Tap Here](tg://user?id={user.id})"
        bio = full.full_user.about or "❌ No bio"
        status = format_last_seen(user.status)
        group_count = len(common.chats)

        # --- Account Age Estimate ---
        if user.id > 2000000000:
            year = "📱 2023+"
        elif user.id > 1500000000:
            year = "📲 2021–22"
        elif user.id > 1000000000:
            year = "📶 2018–20"
        elif user.id > 500000000:
            year = "📞 2015–17"
        else:
            year = "📟 Very Old User"

        # --- Fake Activity Chart ---
        activity_chart = "🗓️ **Activity Chart**\n`" + "█" * 8 + "░" * 4 + "█" * 6 + "░" * 2 + "`"

        # --- Send Final Info ---
        await msg.edit(
f"""
👤 **User Information**

🆔 **Name:** `{name}`
🔖 **Username:** `{username}`
🧿 **User ID:** `{user_id}`
🔗 **Profile Link:** {link}
📝 **Bio:** `{bio}`
⏱️ **Status:** {status}
🖼️ **Profile Pics:** `{pic_count}`
👥 **Common Groups:** `{group_count}`
📅 **Account Age:** {year}

{activity_chart}
""", link_preview=False
        )

    except Exception as e:
        await msg.edit(f"❌ Error: `{str(e)}`")
