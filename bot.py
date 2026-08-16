import os
import sys
import glob
import importlib
import asyncio
import humanize
from telethon import TelegramClient
from telethon.sessions import StringSession
import config_sample as config  # ✅ Make sure this has API_ID, API_HASH, STRING_SESSION, etc.






# ✅ Global client setup using STRING_SESSION
client = TelegramClient(
    StringSession(config.STRING_SESSION),
    config.API_ID,
    config.API_HASH
)

# 👇 Makes 'client' importable via `from bot import client`
sys.modules["bot"] = sys.modules[__name__]

# 🛡️ Module loader with logging and error handling
def load_modules():
    module_path = "modules"
    os.makedirs(module_path, exist_ok=True)
    init_file = os.path.join(module_path, "__init__.py")
    if not os.path.exists(init_file):
        open(init_file, "w").close()

    for file in glob.glob(f"{module_path}/*.py"):
        if file.endswith(".py") and not file.endswith("__init__.py"):
            mod_name = os.path.basename(file)[:-3]
            try:
                importlib.import_module(f"{module_path}.{mod_name}")
                print(f"✅ Loaded module: {mod_name}")
            except Exception as e:
                print(f"❌ Failed to load module {mod_name}: {e}")

# 🧠 Main bot loop
async def main():
    print("⚡ Connecting to Telegram using your STRING_SESSION...")
    await client.start()
    me = await client.get_me()
    print(f"✅ Logged in as: {me.first_name} [@{me.username or 'No Username'}] (ID: {me.id})")
    print("📦 Loading modules...")
    load_modules()
    print("🤖 Bot is online and running! Awaiting commands...")
    await client.run_until_disconnected()

# 🏁 Start the event loop
if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("🔴 Bot stopped manually.")
# .\venv\Scripts\Activate.ps1 = environment activator 