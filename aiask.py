from telethon import events
from openai import OpenAI
from config_sample import OPENAI_API_KEY
from bot import client

PREFIX = r"\$"

client_ai = OpenAI(api_key=OPENAI_API_KEY)


@client.on(events.NewMessage(pattern=rf"^{PREFIX}ai (.+)$"))
async def ai_handler(event):

    prompt = event.pattern_match.group(1).strip()

    msg = await event.reply("🤖 Thinking...")

    try:
        response = client_ai.responses.create(
            model="gpt-5.6",
            input=prompt
        )

        reply_text = response.output_text

        await msg.edit(
            f"💡 **AI says:**\n{reply_text}"
        )

    except Exception as e:
        await msg.edit(
            f"❌ Error: `{str(e)}`"
        )
