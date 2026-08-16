from telethon import events
from bot import client
import json
import asyncio
import os
import random
from permission import OWNER_ID

DATA_FILE = "quiz_data.json"

if os.path.exists(DATA_FILE):
    with open(DATA_FILE, "r") as f:
        data = json.load(f)
else:
    data = {"users": {}, "sets_used": []}

question_sets = [
    [
        {"q": "What is the capital of France?", "a": "B", "o": ["Berlin", "Madrid", "Paris", "Rome"]},
        {"q": "Which planet is known as the Red Planet?", "a": "A", "o": ["Mars", "Jupiter", "Venus", "Saturn"]},
        {"q": "Who wrote Hamlet?", "a": "C", "o": ["Dante", "Homer", "Shakespeare", "Goethe"]},
        {"q": "What is the chemical symbol for water?", "a": "D", "o": ["O2", "CO2", "H2", "H2O"]},
        {"q": "Which continent is the Sahara Desert in?", "a": "A", "o": ["Africa", "Asia", "Europe", "Australia"]}
    ],# Set 1
[
    {"question": "What is the time complexity of binary search in the worst case?",
     "options": ["A. O(n)", "B. O(log n)", "C. O(n log n)", "D. O(1)"], "answer": "B"},

    {"question": "Which gas is most responsible for the greenhouse effect?",
     "options": ["A. Nitrogen", "B. Carbon Dioxide", "C. Oxygen", "D. Methane"], "answer": "B"},

    {"question": "Who developed the theory of relativity?",
     "options": ["A. Newton", "B. Galileo", "C. Einstein", "D. Maxwell"], "answer": "C"},

    {"question": "What does DNA stand for?",
     "options": ["A. Dioxide Nucleic Acid", "B. Deoxyribonucleic Acid", "C. Dual Neuron Acid", "D. None of these"], "answer": "B"},

    {"question": "In computing, what does 'HTTP' stand for?",
     "options": ["A. HyperText Transfer Protocol", "B. Hyper Terminal Text Program", "C. High Transfer Text Protocol", "D. None"], "answer": "A"}
],

# Set 2
[
    {"question": "Which layer of the OSI model handles routing?",
     "options": ["A. Data Link", "B. Session", "C. Network", "D. Transport"], "answer": "C"},

    {"question": "Which planet has the strongest gravity in the solar system?",
     "options": ["A. Jupiter", "B. Saturn", "C. Earth", "D. Mars"], "answer": "A"},

    {"question": "Which Indian mathematician gave the concept of zero?",
     "options": ["A. Bhaskara", "B. Ramanujan", "C. Aryabhata", "D. Panini"], "answer": "C"},

    {"question": "Which metal has the highest conductivity?",
     "options": ["A. Gold", "B. Copper", "C. Silver", "D. Aluminum"], "answer": "C"},

    {"question": "What is the smallest prime number?",
     "options": ["A. 0", "B. 1", "C. 2", "D. 3"], "answer": "C"}
],

# Set 3
[
    {"question": "Who proposed the three laws of motion?",
     "options": ["A. Archimedes", "B. Kepler", "C. Newton", "D. Einstein"], "answer": "C"},

    {"question": "What is the powerhouse of the cell?",
     "options": ["A. Nucleus", "B. Mitochondria", "C. Ribosome", "D. Chloroplast"], "answer": "B"},

    {"question": "What is the derivative of sin(x)?",
     "options": ["A. cos(x)", "B. -cos(x)", "C. sin(x)", "D. -sin(x)"], "answer": "A"},

    {"question": "What does RAM stand for?",
     "options": ["A. Random Access Memory", "B. Read After Memory", "C. Real Application Memory", "D. Run Access Module"], "answer": "A"},

    {"question": "What is the square root of 144?",
     "options": ["A. 10", "B. 12", "C. 14", "D. 16"], "answer": "B"}
],

# Set 4
[
    {"question": "Which instrument is used to measure earthquakes?",
     "options": ["A. Hydrometer", "B. Seismograph", "C. Oscilloscope", "D. Barometer"], "answer": "B"},

    {"question": "Which part of the brain controls voluntary actions?",
     "options": ["A. Cerebrum", "B. Cerebellum", "C. Medulla", "D. Pons"], "answer": "A"},

    {"question": "Which element has atomic number 1?",
     "options": ["A. Oxygen", "B. Hydrogen", "C. Helium", "D. Lithium"], "answer": "B"},

    {"question": "What is the SI unit of electric current?",
     "options": ["A. Volt", "B. Watt", "C. Ampere", "D. Ohm"], "answer": "C"},

    {"question": "Who invented the telephone?",
     "options": ["A. Alexander Graham Bell", "B. Thomas Edison", "C. Nikola Tesla", "D. Marconi"], "answer": "A"}
],

# Set 5
[
    {"question": "Which gas is essential for photosynthesis?",
     "options": ["A. Oxygen", "B. Carbon Dioxide", "C. Nitrogen", "D. Hydrogen"], "answer": "B"},

    {"question": "Who painted the Mona Lisa?",
     "options": ["A. Picasso", "B. Van Gogh", "C. Da Vinci", "D. Michelangelo"], "answer": "C"},

    {"question": "What is the formula for the area of a circle?",
     "options": ["A. 2πr", "B. πr²", "C. πd", "D. r²"], "answer": "B"},

    {"question": "What is the boiling point of water at sea level?",
     "options": ["A. 50°C", "B. 100°C", "C. 212°C", "D. 120°C"], "answer": "B"},

    {"question": "What does CPU stand for?",
     "options": ["A. Central Performance Unit", "B. Computer Processing Unit", "C. Central Processing Unit", "D. Core Program Unit"], "answer": "C"}
]
    # Add 33 more sets here...
]

@client.on(events.NewMessage(pattern=r"^\$quiz$"))
async def start_quiz(event):
    await event.reply("📝 Please register using: `name surname age` (all separated by space)")

@client.on(events.NewMessage(pattern=r"^(\w+)\s(\w+)\s(\d{1,3})$"))
async def register_user(event):
    user_id = str(event.sender_id)
    if user_id in data["users"]:
        await event.reply("❗ You are already registered.")
        return

    name, surname, age = event.pattern_match.group(1), event.pattern_match.group(2), event.pattern_match.group(3)
    user_number = len(data["users"]) + 1

    if len(data["sets_used"]) >= len(question_sets):
        data["sets_used"] = []
    available_sets = [i for i in range(len(question_sets)) if i not in data["sets_used"]]
    set_index = random.choice(available_sets)
    data["sets_used"].append(set_index)

    data["users"][user_id] = {
        "number": user_number,
        "name": f"{name} {surname}",
        "age": age,
        "score": 0,
        "correct": 0,
        "wrong": 0,
        "unattempted": 0,
        "set": set_index
    }
    save_data()

    await event.reply(f"✅ Registered as User {user_number}: {name} {surname}, Age {age}\n🎮 Starting your quiz...")
    await asyncio.sleep(2)
    await ask_questions(event, user_id)

async def ask_questions(event, user_id):
    user = data["users"][user_id]
    question_set = question_sets[user["set"]]
    for i, q in enumerate(question_set):
        options = f"\nA. {q['o'][0]}\nB. {q['o'][1]}\nC. {q['o'][2]}\nD. {q['o'][3]}"
        question_text = f"❓ Q{i+1}: {q['q']}{options}\n\n⏱ You have 25 seconds to reply with A/B/C/D."
        await event.respond(question_text)

        try:
            response = await client.wait_for(events.NewMessage(from_users=int(user_id)), timeout=25)
            ans = response.raw_text.strip().upper()
            if ans == q["a"]:
                user["score"] += 1
                user["correct"] += 1
                await event.respond("✅ Correct!")
            elif ans in ["A", "B", "C", "D"]:
                user["wrong"] += 1
                await event.respond("❌ Incorrect!")
            else:
                user["unattempted"] += 1
                await event.respond("⌛ Timeout or Invalid Response. Not Attempted.")
        except asyncio.TimeoutError:
            user["unattempted"] += 1
            await event.respond("⌛ Timeout! Moving to next question...")

        await asyncio.sleep(1)

    await event.respond(f"🏁 Quiz Over!\n✅ Correct: {user['correct']}\n❌ Wrong: {user['wrong']}\n❓ Unattempted: {user['unattempted']}\n🎯 Total Score: {user['score']}")
    save_data()

@client.on(events.NewMessage(pattern=r"^\$myquizscore$"))
async def myscore(event):
    user_id = str(event.sender_id)
    if user_id not in data["users"]:
        await event.reply("❗ You are not registered. Type $quiz to start.")
        return
    u = data["users"][user_id]
    await event.reply(f"📊 Scorecard for {u['name']} (User {u['number']})\n✅ Correct: {u['correct']}\n❌ Wrong: {u['wrong']}\n❓ Unattempted: {u['unattempted']}\n🎯 Score: {u['score']}")

@client.on(events.NewMessage(pattern=r"^\$leaderboard$"))
async def leaderboard(event):
    if not data["users"]:
        await event.reply("📉 No users registered yet.")
        return
    sorted_users = sorted(data["users"].values(), key=lambda x: x["score"], reverse=True)
    msg = "🏆 Leaderboard:\n"
    medals = ["🥇", "🥈", "🥉"]
    for idx, user in enumerate(sorted_users):
        medal = medals[idx] if idx < 3 else f"{idx+1}."
        msg += f"{medal} {user['name']} – {user['score']} pts\n"
    await event.reply(msg)

@client.on(events.NewMessage(pattern=r"^\$resetleaderboard$"))
async def reset_leaderboard(event):
    if event.sender_id != OWNER_ID:
        await event.reply("❌ Only the bot owner can reset the leaderboard.")
        return
    data["users"] = {}
    data["sets_used"] = []
    save_data()
    await event.reply("♻️ Leaderboard has been reset.")

def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)
