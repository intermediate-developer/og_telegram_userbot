from telethon import events
from bot import client

PREFIX = r"\$"


HELP_TEXT = """
╭━━━ 🛠️ MY USERBOT ━━━╮

📌 UTILITY
$ping
$uptime
$net
$pingtest
$whois

🔥 ROAST
$roast
$roast 5
$roast @username
$roast @username 5
$unroast
$unroast @username

🎮 FUN
$fact
$quote
$thisorthat
$mood happy
$mood sad
$mood chill
$mood breakup
$styletip
$makeuptip
$about boys 13-11
$about girls 13-11

$joke
$joke dark
$joke nonveg

$truth
$truth boys
$truth girls
$dare
$dare boys
$dare girls

🎯 FUN RATING
$hornyrate name
$naughtyrate name
$bedscore name
$kink name
$simpcheck name
$simpcheck username

🧮 CALCULATOR
$calculate 2+2
$calculate solve x^2-4
$calculate derivative x^2
$calculate integrate x^2
$calculate limit 1/x
$calculate vector 1,2,3 4,5,6

📊 GRAPHS
$calculate plot sin(x)
$calculate plot x^2
$calculate bar A:10,B:20
$calculate pie A:10,B:20
$calculate hist 1 2 3 4 5
$calculate scatter 1 2 3; 2 4 6

╰━━━━━━━━━━━━━━━━━━━━━━╯

💡 Type $help anytime to see this menu.
"""


@client.on(events.NewMessage(pattern=rf"^{PREFIX}help$"))
async def help_command(event):
    await event.reply(HELP_TEXT)