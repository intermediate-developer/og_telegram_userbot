from telethon.events import ChatAction

from config_sample import OWNER_ID
from bot import client

@client.on(ChatAction)
async def welcome(event):
    if event.user_joined or event.user_added:
        user = await event.get_user()
        await event.reply(f"🦇 Welcome to the shadows, **{user.first_name}**.")
