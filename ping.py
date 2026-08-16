from telethon import events
from time import time
import speedtest
import platform, psutil, datetime
from permission import is_owner
from bot import client  # Make sure client is from bot.py
import asyncio

PREFIX = r"\$"  # Regex-escaped dollar sign

@client.on(events.NewMessage(pattern=rf"^{PREFIX}ping(?:\s+@?\w+)?$"))
async def ping_handler(event):
    if not is_owner(event):
        return
    start = time()
    m = await event.reply("🏓 Pinging...")
    end = time()
    duration = (end - start) * 1000
    emoji = "🟢" if duration < 200 else "🟡" if duration < 500 else "🔴"
    bar = "█" * min(5, int(duration // 100)) + "▒" * (5 - min(5, int(duration // 100)))
    await m.edit(f"**{emoji} Pong!** `{int(duration)}ms`\n`{bar}`")

@client.on(events.NewMessage(pattern=rf"^{PREFIX}pingtest$"))
async def pingtest_handler(event):
    if not is_owner(event):
        return
    msg = await event.reply("⚙️ Running PingTest...")
    for i in range(1, 4):
        await msg.edit(f"🏓 PingTest {i}...")
        await asyncio.sleep(0.5)
    await msg.edit("✅ PingTest complete!")

@client.on(events.NewMessage(pattern=rf"^{PREFIX}net$"))
async def net_handler(event):
    if not is_owner(event):
        return
    m = await event.reply("🌐 Testing network speed...")
    s = speedtest.Speedtest()
    s.download()
    s.upload()
    ping = s.results.ping
    down = s.results.download / 1024 / 1024
    up = s.results.upload / 1024 / 1024
    await m.edit(f"**📶 Network Speed Test**\n"
                 f"🟢 Ping: `{ping:.2f} ms`\n"
                 f"⬇️ Download: `{down:.2f} Mbps`\n"
                 f"⬆️ Upload: `{up:.2f} Mbps`")

@client.on(events.NewMessage(pattern=rf"^{PREFIX}uptime$"))
async def uptime_handler(event):
    if not is_owner(event):
        return
    boot_time = datetime.datetime.fromtimestamp(psutil.boot_time())
    now = datetime.datetime.now()
    uptime = now - boot_time
    sysinfo = platform.uname()
    await event.reply(f"**🕰️ Uptime:** `{str(uptime).split('.')[0]}`\n"
                      f"🖥️ System: `{sysinfo.system} {sysinfo.release}`\n"
                      f"💾 RAM: `{psutil.virtual_memory().percent}% used`")
