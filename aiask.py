from telethon import events
from config_sample import OPENAI_API_KEY
from openai import OpenAI
from bot import client

PREFIX = r"\$"
client_ai = OpenAI(api_key=OPENAI_API_KEY)

@client.on(events.NewMessage(pattern=rf"^{PREFIX}ai (.+)"))
async def ai_handler(event):
    prompt = event.pattern_match.group(1)
    msg = await event.reply("🤖 Thinking...")

    try:
        response = client_ai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        reply_text = response.choices[0].message.content
        await msg.edit(f"💡 **AI says:**\n{reply_text}")
    except Exception as e:
        await msg.edit(f"❌ Error: {e}")
