# modules/fun.py

import random
from telethon import events
from bot import client  # ✅ Ye client tumhare bot.py se aata hai
from permission import is_owner  # Optional, agar chaho to laga sakte ho

PREFIX = r"\$"

@client.on(events.NewMessage(pattern=rf"^{PREFIX}quote$"))
async def send_quote(event):
    quotes = [
        "✨ Believe in yourself and you’re halfway there.",
        "🌸 You are enough just as you are.",
        "🌈 Good things take time. Keep going.",
        "🦋 Beautiful things happen when you let go of negativity."
          "✨ Believe in yourself and you're halfway there.",
    "🌱 Every flower blooms in its own time.",
    "🚀 Dreams don’t work unless you do.",
    "🌈 Chase your vision, not the crowd.",
    "🦋 Growth is uncomfortable because you’ve never been here before.",
    "🎯 Focus on the step in front of you, not the whole staircase.",
    "🔥 You were born to stand out, not fit in.",
    "💫 Small steps every day lead to big results.",
    "🧠 Doubt kills more dreams than failure ever will.",
    "🌟 Progress over perfection — always.",
    "🏞️ Don’t wait for the perfect moment, take the moment and make it perfect.",
    "🕰️ Your future is created by what you do today.",
    "🎈 You are stronger than your excuses.",
    "🌊 A smooth sea never made a skilled sailor.",
    "📖 Make your story worth telling.",
    "🌙 Even the darkest night will end and the sun will rise.",
    "💡 You don’t have to be extreme, just consistent.",
    "🎨 You are the artist of your own life. Don’t hand the brush to anyone else.",
    "🧭 Trust the wait. Embrace the uncertainty. Enjoy the beauty of becoming.",
    "🪞 Be the kind of person you needed when you were younger.",
    "💥 If it doesn’t challenge you, it won’t change you.",
    "🏹 Aim high, stay grounded.",
    "🌸 Your pace doesn’t matter, forward is forward.",
    "🍂 You’re not behind. You’re just on your own timeline.",
    "🦅 Don’t downgrade your dream to match your reality.",
    "🧗‍♂️ The climb may be tough, but the view is worth it.",
    "📍Stay present, stay powerful.",
    "☁️ The comeback is always stronger than the setback.",
    "🧘‍♀️ Peace begins the moment you choose not to allow another person or event to control your emotions.",
    "🧬 You are evolving, not failing.",
    "🌤️ Your mind is a garden. Your thoughts are the seeds.",
    "🔓 Sometimes, the key to everything is letting go.",
    "👣 Keep going. You’re closer than you think.",
    "🛤️ Don’t fear moving slowly, fear standing still.",
    "🧲 Be a magnet for positivity.",
    "📶 Energy flows where attention goes.",
    "🧨 You don’t find the light by avoiding the darkness.",
    "🌻 Stop shrinking to fit places you’ve outgrown.",
    "📸 One day your “I can’t” will be your “I did.”",
    "🛠️ Build the life you can’t wait to wake up to.",
    "💎 Stay real. Stay rare.",
    "🧳 You are allowed to start over as many times as you need.",
    "🎢 Feel the fear and do it anyway.",
    "🧊 Cool heads create calm futures.",
    "🪶 Speak kindly to yourself — you're listening.",
    "🛎️ Don’t let perfection become the enemy of progress.",
    "🎆 Your vibe attracts your tribe.",
    "🥇 Discipline beats motivation every time.",
    "🏜️ You didn’t come this far just to come this far.",
    "🎐 Inhale confidence, exhale doubt.",
    "🛸 Be weird. Be authentic. Be unforgettable.",
    "📬 Be patient. Some things take time to bloom.",
    "🌪️ Storms make trees take deeper roots."
    ]
    await event.reply(random.choice(quotes))


@client.on(events.NewMessage(pattern=rf"^{PREFIX}thisorthat$"))
async def this_or_that(event):
    prompts = [
    "Beach 🌊 or Mountains 🏔️?",
    "🍕 Pizza or 🍔 Burger?",
    "📚 Books or 🎬 Netflix?",
    "☕ Coffee or 🍵 Tea?",
    "👟 Sneakers or 👠 Heels?",
    "🐶 Dogs or 🐱 Cats?",
    "🛌 Sleep in or 🏃 Early morning walk?",
    "🎧 Headphones or 🔊 Speakers?",
    "🌧️ Rainy day or ☀️ Sunny day?",
    "🎡 Carnival or 🎨 Museum?",
    "🛍️ Shopping or 📦 Online orders?",
    "🎮 Video games or 🧩 Board games?",
    "👗 Dress up or 👚 Casual wear?",
    "🍫 Chocolate or 🍬 Candy?",
    "✈️ Travel solo or 🚗 Road trip with friends?",
    "📷 Instagram or 🧵 Threads?",
    "💌 Texting or 📞 Calling?",
    "👻 Horror or 😂 Comedy?",
    "🎶 Pop music or 🎸 Rock?",
    "🌃 City lights or 🌲 Countryside?",
    "🖋️ Writing or 🎨 Drawing?",
    "🕺 Dancing or 🎤 Singing?",
    "💸 Money or ❤️ Love?",
    "🧊 Cold drinks or ☕ Hot coffee?",
    "🌼 Spring or ❄️ Winter?",
    "📱 Android or 🍏 iPhone?",
    "🎓 Study alone or 🧑‍🤝‍🧑 Group study?",
    "🌍 Explore the world or 🏠 Stay cozy at home?",
    "🖤 Black outfit or 🎨 Colorful outfit?",
    "👽 Aliens or 🧛 Vampires?",
    "📅 Past or 🔮 Future?",
    "🧁 Cake or 🍦 Ice cream?",
    "🎒 Backpack or 👜 Handbag?",
    "👓 Glasses or 🕶️ Shades?",
    "🖼️ Art class or 🎼 Music class?",
    "🍟 Fries or 🍝 Pasta?",
    "🛌 Lazy Sunday or ✨ Productive Saturday?",
    "🎨 Paint or ✏️ Sketch?",
    "📺 TV series or 🎞️ Movies?",
    "🦸 Marvel or 🦇 DC?",
    "🌈 Rainbow or 🌌 Galaxy?",
    "📓 Journaling or 🧘 Meditation?",
    "🚲 Cycling or 🏊 Swimming?",
    "🍿 Sweet popcorn or 🧂 Salty popcorn?",
    "🕹️ Console gaming or 📱 Mobile gaming?",
    "🦋 Butterfly tattoo or 🐍 Snake tattoo?",
    "🌙 Night owl or ☀️ Early bird?",
    "📦 Minimalism or 💎 Maximalism?",
    "🎁 Giving gifts or 🎉 Receiving gifts?",
    "🧩 Puzzles or ♟️ Chess?",
    "🪩 Party night or 🍿 Movie night?",
    "🤖 Robots or 🧠 AI brains?"
    ]
    await event.reply(random.choice(prompts))


@client.on(events.NewMessage(pattern=rf"^{PREFIX}mood\s+(\w+)$"))
async def mood_music(event):
    mood = event.pattern_match.group(1).lower()
    
    mood_songs = {
        "happy": [
            "https://youtu.be/ZbZSe6N_BXs",  # Pharrell – Happy
            "https://youtu.be/fLexgOxsZu0",
            "https://youtu.be/t5Sd5c4o9UM",
            "https://youtu.be/CduA0TULnow",
            "https://youtu.be/KQetemT1sWc",
            "https://youtu.be/09R8_2nJtjg",
            "https://youtu.be/3tmd-ClpJxA",
            "https://youtu.be/OPf0YbXqDm0",
            "https://youtu.be/5NV6Rdv1a3I",
            "https://youtu.be/4uLU6ZyHgsU",
            "https://youtu.be/QJO3ROT-A4E",
            "https://youtu.be/450p7goxZqg",
            "https://youtu.be/lWA2pjMjpBs",
            "https://youtu.be/SlPhMPnQ58k",
            "https://youtu.be/0KSOMA3QBU0",
            "https://youtu.be/y6Sxv-sUYtM",
            "https://youtu.be/LsoLEjrDogU",
            "https://youtu.be/8xg3vE8Ie_E",
            "https://youtu.be/09R8_2nJtjg",
            "https://youtu.be/oxqnFJ3lp5k",
            "https://youtu.be/AbPED9bisSc",
            "https://youtu.be/e-ORhEE9VVg",
            "https://youtu.be/nfWlot6h_JM",
            "https://youtu.be/gJLIiF15wjQ",
            "https://youtu.be/iS1g8G_njx8",
            "https://youtu.be/t3cH5bj3s38",
            "https://youtu.be/A_MjCqQoLLA",
            "https://youtu.be/uelHwf8o7_U",
            "https://youtu.be/NgHuXEk5yLk",
            "https://youtu.be/jUQyHI6nE4I"
        ],
        "sad": [
            "https://youtu.be/hLQl3WQQoQ0",  # Adele – Someone Like You
            "https://youtu.be/RB-RcX5DS5A",
            "https://youtu.be/JUqgRhXU8gE",
            "https://youtu.be/2Vv-BfVoq4g",
            "https://youtu.be/rCLB9l5oab8",
            "https://youtu.be/BcqxLCWn-CE",
            "https://youtu.be/mWRsgZuwf_8",
            "https://youtu.be/LPn0KFlbqX8",
            "https://youtu.be/KkGVmN68ByU",
            "https://youtu.be/yKNxeF4KMsY",
            "https://youtu.be/V1Pl8CzNzCw",
            "https://youtu.be/8UVNT4wvIGY",
            "https://youtu.be/S2Cti12XBw4",
            "https://youtu.be/JYIaWeVL1eM",
            "https://youtu.be/hoNb6HuNmU0",
            "https://youtu.be/8xg3vE8Ie_E",
            "https://youtu.be/x5GuBa4BbnU",
            "https://youtu.be/ikHkXgEUgBM",
            "https://youtu.be/DLzxrzFCyOs",
            "https://youtu.be/h_ylEtd6nJs",
            "https://youtu.be/9yRme0C2pmI",
            "https://youtu.be/8dKz4u-vhfA",
            "https://youtu.be/kXYiU_JCYtU",
            "https://youtu.be/HUHC9tYz8ik",
            "https://youtu.be/EYkRF_FmD40",
            "https://youtu.be/4N3N1MlvVc4",
            "https://youtu.be/IcrbM1l_BoI",
            "https://youtu.be/VPRjCeoBqrI",
            "https://youtu.be/CUjIY_XxF1g",
            "https://youtu.be/pRpeEdMmmQ0"
        ],
        "chill": [
            "https://youtu.be/2Vv-BfVoq4g",  # Ed Sheeran – Perfect
            "https://youtu.be/K0ibBPhiaG0",
            "https://youtu.be/NGLxoKOvzu4",
            "https://youtu.be/E07s5ZYygMg",
            "https://youtu.be/8iU8LPEa4o0",
            "https://youtu.be/eY52Zsg-KVI",
            "https://youtu.be/Io0fBr1XBUA",
            "https://youtu.be/EX7qzD7V7zM",
            "https://youtu.be/0morCX52zwQ",
            "https://youtu.be/DtVBCG6ThDk",
            "https://youtu.be/3AtDnEC4zak",
            "https://youtu.be/BoEKWtgJQAU",
            "https://youtu.be/TUVcZfQe-Kw",
            "https://youtu.be/1-xGerv5FOk",
            "https://youtu.be/XRz2QVbp-bw",
            "https://youtu.be/1rNFkEVjmiI",
            "https://youtu.be/wFzVJtOEIbU",
            "https://youtu.be/GCdwKhTtNNw",
            "https://youtu.be/zVhDy7U5uM4",
            "https://youtu.be/KkGVmN68ByU",
            "https://youtu.be/Cwkej79U3ek",
            "https://youtu.be/FYFop4JYZKc",
            "https://youtu.be/3YxaaGgTQYM",
            "https://youtu.be/wEWF2xh5E8s",
            "https://youtu.be/papuvlVeZg8",
            "https://youtu.be/bSfpSOBD30U",
            "https://youtu.be/rgFQ6WmxdMs",
            "https://youtu.be/MJ6H1tLd7_U",
            "https://youtu.be/WbYvF93AaCM",
            "https://youtu.be/jXQa2h8Z3mw"
        ],
        "breakup": [
            "https://youtu.be/LsoLEjrDogU",  # Adele – Rolling in the Deep
            "https://youtu.be/mWRsgZuwf_8",
            "https://youtu.be/uelHwf8o7_U",
            "https://youtu.be/yKNxeF4KMsY",
            "https://youtu.be/TUVcZfQe-Kw",
            "https://youtu.be/V1Pl8CzNzCw",
            "https://youtu.be/DUWZf0pTMA8",
            "https://youtu.be/1-xGerv5FOk",
            "https://youtu.be/hhHb8fGFDaU",
            "https://youtu.be/NaGLVS5b_ZY",
            "https://youtu.be/nfWlot6h_JM",
            "https://youtu.be/0KSOMA3QBU0",
            "https://youtu.be/JW5meKfy3fY",
            "https://youtu.be/kXYiU_JCYtU",
            "https://youtu.be/tX1_h3Nz6RM",
            "https://youtu.be/yPEzL-GJ1YE",
            "https://youtu.be/UqSww10eeKw",
            "https://youtu.be/5anLPw0Efmo",
            "https://youtu.be/FyASdjZE0R0",
            "https://youtu.be/9yRme0C2pmI",
            "https://youtu.be/S2Cti12XBw4",
            "https://youtu.be/DEzREJbln-o",
            "https://youtu.be/A_MjCqQoLLA",
            "https://youtu.be/ZbZSe6N_BXs",
            "https://youtu.be/LsoLEjrDogU",
            "https://youtu.be/8UVNT4wvIGY",
            "https://youtu.be/8xg3vE8Ie_E",
            "https://youtu.be/Sy6x0hhadBg",
            "https://youtu.be/6zGQSWib32I",
            "https://youtu.be/C-u5WLJ9Yk4"
        ]
    }

    if mood in mood_songs:
        song = random.choice(mood_songs[mood])
        await event.reply(f"🎵 Here's a **{mood}** mood song:\n{song}")
    else:
        await event.reply("🎧 Please choose a valid mood: `happy`, `sad`, `chill`, `breakup`.")


@client.on(events.NewMessage(pattern=rf"^{PREFIX}styletip$"))
async def style_tip(event):
    tips = [
        "👗 Pair a pastel top with neutral bottoms for a clean look.",
        "💅 Nail polish that matches your mood = instant glow-up.",
        "🕶️ Sunglasses add mystery and confidence to any outfit.",
        "🧣 Accessories can turn boring into bold — try it!"
        "👗 A denim jacket adds effortless cool to any outfit.",
    "👠 Heels change your posture and confidence instantly.",
    "👚 Tuck in your shirt for a polished look in seconds.",
    "🧥 Layering is your best friend in unpredictable weather.",
    "🧦 Don’t fear bold socks — they add personality.",
    "🎒 Backpacks can be stylish *and* practical.",
    "👖 Roll up jeans slightly to show off your shoes.",
    "👒 Hats aren’t just cute — they save bad hair days.",
    "🧣 Scarves can level up a boring outfit.",
    "🕶️ Sunglasses = instant celebrity vibes.",
    "🧤 Monochrome outfits always look classy.",
    "📿 Layer necklaces to make a plain tee pop.",
    "👞 Clean shoes make any outfit feel fresh.",
    "🎀 A belt can turn a baggy dress into a statement.",
    "💄 A bold lip color can elevate basic outfits.",
    "🧵 Tailoring even cheap clothes makes them look expensive.",
    "🌈 Color blocking shows confidence — experiment!",
    "👜 Bags should match your energy, not just the outfit.",
    "👕 Oversized tops + fitted bottoms = balance.",
    "🧢 A sporty cap adds edge to girly fits.",
    "🧳 Invest in timeless basics before trends.",
    "🧼 Take care of your clothes, they’ll take care of your style.",
    "📸 Dress like you're meeting your future self.",
    "🍂 Seasonal tones make outfits feel intentional.",
    "👘 Kimono or shrug = elegance in 5 seconds.",
    "🥼 Try mixing formal + casual — like blazer + sneakers.",
    "🧚‍♀️ A flowy skirt always feels like freedom.",
    "🎽 Crop tops + high-waist = flattering combo.",
    "🌟 Let accessories speak if your outfit is simple.",
    "👡 Don’t suffer for fashion — comfort radiates confidence.",
    "🎩 Classic never goes out of style.",
    "💼 Dress for the job you want — even if it’s CEO of vibes.",
    "🔮 Experiment, but know your style staples.",
    "🧶 Textures make a big difference — mix cotton with leather, denim, or silk.",
    "🌸 Prints are playful — floral, geometric, or abstract.",
    "📏 Fit is more important than brand.",
    "👘 Neutral colors are versatile — build your base wardrobe around them.",
    "🧢 Street style is real fashion — don’t sleep on it.",
    "👡 Don’t underestimate the power of good footwear.",
    "👚 Confidence is your best accessory.",
    "🎯 Less is more. But sometimes, *more is more*.",
    "🧵 Stitch your personality into your clothes.",
    "🎠 Vintage finds are fashion treasure.",
    "🧥 A long coat gives drama and style.",
    "🎨 Match your outfit with your mood for fun days.",
    "🎉 Break the rules — fashion is self-expression.",
    "🚦 Never wear something that dims your confidence.",
    "🍭 Style is how you say hello without speaking.",
    "🛍️ Reuse and remix. Style isn’t about *new*, it’s about *you*.",
    "🖼️ Dress like you're the artwork, not the background.",
    "🎤 When in doubt, wear black and slay."
    ]
    await event.reply(random.choice(tips))


@client.on(events.NewMessage(pattern=rf"^{PREFIX}makeuptip$"))
async def makeup_tip(event):
    tips = [
        "💄 Nude lips + winged liner = effortless glam.",
        "🌟 A dab of highlighter on the nose tip = instant shine.",
        "🧼 Always remove makeup before sleeping. Skin thanks you!",
        "🎨 Experiment with soft pink or peach for a fresh look."
          "💋 Exfoliate lips before applying lipstick for a smooth finish.",
    "🎨 Match blush to your undertone — warm or cool.",
    "✨ Use setting spray to lock your masterpiece.",
    "🖌️ Blend foundation down your neck for even tone.",
    "🧴 Hydrate skin before makeup for better finish.",
    "🪞 Use concealer in an upside-down triangle under the eye.",
    "🔮 Try colored eyeliner for a bold twist.",
    "🎯 Don’t skip primer — it’s your canvas base.",
    "🌟 Highlighter on cheekbones = instant glow.",
    "🖍️ Lipliner = sharp definition and longer wear.",
    "🎀 Don’t over-pluck brows — fluffy is in.",
    "💧 Mist your face for a dewy finish.",
    "🪶 Less is more — unless you're going full glam.",
    "🧽 Clean your brushes weekly. Please.",
    "🌸 Blush on nose = cute sun-kissed vibe.",
    "🖌️ Dab foundation with a sponge for airbrush effect.",
    "🌈 Experiment with pastel shadows for soft drama.",
    "🌑 Use brown eyeliner for a softer daytime look.",
    "🌙 Don’t sleep in makeup — your skin needs rest too.",
    "🔥 Use eyeshadow as highlighter for matching glow.",
    "🧼 Micellar water removes makeup gently.",
    "🎠 Apply mascara in zig-zag motion for volume.",
    "🎯 Brows frame the face — fill them right.",
    "🎭 Use concealer one shade lighter to highlight.",
    "🌻 Gold shimmer flatters most skin tones.",
    "🧊 Keep eye cream chilled for puffiness control.",
    "🔲 Set concealer with translucent powder to avoid creasing.",
    "🎨 Play with bold colors. You’re art.",
    "🕯️ Natural light is the best mirror.",
    "💅 A good base = flawless finish.",
    "🧴 Sunscreen before makeup, always.",
    "🎈 Don’t forget your ears and jawline when blending!",
    "🧽 For full glam, layer cream + powder products.",
    "🧤 Tap foundation, don’t drag.",
    "🌬️ Let layers dry before applying more.",
    "🪞 Light contour = natural dimension.",
    "🎯 Clean brows + mascara = fast face fix.",
    "🧊 Ice face before makeup for smooth base.",
    "👁️ Apply liner close to lash line for definition.",
    "🌟 Inner eye highlight makes eyes pop.",
    "🖍️ Overdraw lips slightly — not excessively — for fuller look.",
    "🌸 Cream blush = skin-like finish.",
    "📸 Always do makeup in front of a mirror, not phone camera.",
    "🧼 Wipe off fallout with micellar pad.",
    "💅 Let each layer settle — don’t rush.",
    "🧪 Mix foundation with moisturizer for a tinted glow.",
    "🌺 Blending = best friend. Harsh lines ruin magic.",
    "🖌️ Always prep your skin before any glam.",
    "🔮 Makeup is self-love. Enjoy the process."
    ]
    await event.reply(random.choice(tips))



# 🧠 Full Birthday Personality Game
@client.on(events.NewMessage(pattern=rf"^{PREFIX}about (boys|girls) (\d{{2}})-(\d{{2}})$"))

async def birthday_about(event):
    gender, day, month = event.pattern_match.groups()
    bday_key = f"{day}-{month}"

    girls_traits = {}
    boys_traits = {}

    # Extended and unique traits
    girl_trait_pool = [
        "🌸 Sweet soul with a spark of fire.", "💖 Creative, curious, and charming.", "🌈 Always bringing joy to others.",
        "🌟 Bold choices, beautiful heart.", "🦥 Dreamy mind with sharp wit.", "🍓 Spreads love like confetti.",
        "🪐 Unique aura, cosmic vibes.", "💅 Soft but strong — a quiet storm.", "🎀 Kind heart, unstoppable spirit.",
        "📸 Aesthetic queen with real goals.", "👑 Confidence with compassion — rare gem.", "🧁 Brings sweetness to any room.",
        "🍁 Peaceful vibes, autumn soul.", "🌼 Radiates kindness and calm.", "🎨 Artistic touch in everything she does.",
        "🧙‍♀️ Looks delicate, stronger than storms.", "🎤 Has a voice that calms chaos.",
        "💃 Born to shine and slay.", "🧠 Wise beyond her years.", "🧸 A rare mix of dreams and reality."
    ] * 50

    boy_trait_pool = [
        "🔥 Confident and kind — rare combo.", "🎷 Deep vibes and clever mind.", "⚡ Witty, wild, and wonderful.",
        "🌊 Calm outside, storm inside.", "🏆 Natural leader with a soft core.", "💫 Always thinking big, dreaming bigger.",
        "🧩 Mysterious charm that draws people in.", "🌟 Gentle soul with steel will.", "📚 Quiet thinker, loud achiever.",
        "🕶️ Style and brains in balance.", "🎮 Loyal, lowkey competitive, always fun.", "🌿 Passionate heart with perfect aim.",
        "🌙 Cool aura with warm intentions.", "🚀 Big goals, grounded moves.", "🎯 Focused, fearless, and friendly.",
        "🎸 Rockstar soul in a calm disguise.", "🧠 Smart, respectful, and driven.",
        "💁‍♂️ Brave when needed, kind by default.", "⚽ Energetic spirit, loyal friend.",
        "💼 Future CEO vibes with humble roots."
    ] * 50

    used_dates = set()
    random.shuffle(girl_trait_pool)
    random.shuffle(boy_trait_pool)

    girl_index = 0
    boy_index = 0

    for m in range(1, 13):
        for d in range(1, 32):
            try:
                if m == 2 and d > 29:
                    continue
                elif m in [4, 6, 9, 11] and d > 30:
                    continue
                bkey = f"{d:02d}-{m:02d}"
                if bkey in used_dates:
                    continue

                # Special trait for 13-11
                if bkey == "13-11":
                    girls_traits[bkey] = "🦇 Most powerful and mysteriously enchanting — a real-life vampire soul."
                    boys_traits[bkey] = "🦇 Dangerous mind, unshaken heart — born to lead shadows like a true legend."
                else:
                    girls_traits[bkey] = girl_trait_pool[girl_index % len(girl_trait_pool)]
                    boys_traits[bkey] = boy_trait_pool[boy_index % len(boy_trait_pool)]
                    girl_index += 1
                    boy_index += 1

                used_dates.add(bkey)
            except:
                continue

    trait = girls_traits.get(bday_key) if gender == "girls" else boys_traits.get(bday_key)
    if not trait:
        trait = "✨ You’re a cosmic mystery! Unique, unpredictable, and full of stardust."

    await event.reply(
        f"🗓️ Birthdate: {bday_key}\n"
        f"👤 For: {gender.title()}\n"
        f"💫 {trait}"
    )


