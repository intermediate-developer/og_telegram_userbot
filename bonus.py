# bonus.py

from telethon import events
from bot import client
import requests
import random

# ✅ $fact command
fun_facts = [
    "Honey never spoils. Archaeologists found 3000-year-old honey that was still edible.",
    "Octopuses have three hearts.",
    "Bananas are berries, but strawberries are not.",
    "Your nose can remember 50,000 different scents.",
    "The Eiffel Tower grows taller in summer due to heat.",
    "Hot water can freeze faster than cold water (Mpemba effect).",
    "Some cats are allergic to humans.",
    "Sharks existed before trees.",
    "Sloths can hold their breath longer than dolphins.",
    "You can’t hum while holding your nose.",
    "Oxford University is older than the Aztec Empire.",
    "A day on Venus is longer than a year on Venus.",
    "Butterflies can taste with their feet.",
    "There are more trees on Earth than stars in the Milky Way.",
    "Wombat poop is cube-shaped.",
    "Koalas have fingerprints similar to humans.",
    "There are more fake flamingos than real ones.",
    "The inventor of the frisbee became a frisbee after death.",
    "Some turtles can breathe through their butts.",
    "Cows have best friends and get stressed when separated."
    "Honey never spoils, archaeologists have found pots of it in ancient tombs still edible,",
"A day on Venus is longer than a year on Venus,",
"Bananas are berries, but strawberries aren’t,",
"The Eiffel Tower can grow over 6 inches taller during summer due to heat expansion,",
"Octopuses have three hearts and blue blood,",
"The heart of a blue whale is the size of a small car,",
"A single strand of human hair can support up to 100 grams of weight,",
"A group of flamingos is called a 'flamboyance',",
"The inventor of the microwave only received $2 for his discovery,",
"Sharks existed before trees did,",
"Sloths can hold their breath longer than dolphins,",
"Some cats are allergic to humans,",
"Butterflies can taste with their feet,",
"The unicorn is the national animal of Scotland,",
"Space smells like burnt steak according to astronauts,",
"Sea otters hold hands while sleeping so they don’t drift apart,",
"Your brain uses about 20% of your body’s energy,",
"The human nose can detect over 1 trillion scents,",
"The dot over the letter 'i' is called a tittle,",
"A cloud can weigh over a million pounds,",
"A snail can sleep for up to 3 years at a time,",
"Most wasabi served in restaurants is actually colored horseradish,",
"The first computer bug was a real moth stuck in a machine,",
"A group of crows is called a murder,",
"Koalas have fingerprints almost identical to humans,",
"Hot water freezes faster than cold water — known as the Mpemba effect,",
"There’s a basketball court on the top floor of the US Supreme Court building,",
"Water makes different pouring sounds depending on the temperature,",
"The smell of freshly cut grass is a plant distress signal,",
"Humans are the only animals that blush,",
"The tongue is the only muscle attached at only one end,",
"Tomatoes have more genes than humans,",
"The average person walks the equivalent of five times around the world in their lifetime,",
"The majority of dust in your home is made from dead skin cells,",
"A jiffy is a real unit of time: 1/100th of a second,",
"The inventor of Pringles is buried in a Pringles can,",
"An octopus has nine brains and can taste through its arms,",
"A bolt of lightning is five times hotter than the surface of the sun,",
"Penguins propose with pebbles to attract a mate,",
"A shrimp’s heart is in its head,",
"Avocados are poisonous to birds,",
"The world’s largest desert is Antarctica, not the Sahara,",
"A small child could swim through the veins of a blue whale,",
"Humans share about 60% of their DNA with bananas,",
"An apple can float in water because it’s 25% air,",
"Kangaroos can't walk backwards,",
"Cleopatra lived closer to the moon landing than to the Great Pyramid being built,",
"The total weight of all ants on Earth is close to the total weight of all humans,",
"Glass is actually a very slow-moving liquid,",
"Some turtles can breathe through their butts,",
"A group of porcupines is called a prickle,",
"The tongue print is as unique as a fingerprint,",
"The average human has more bacteria in their mouth than there are people on Earth,",
"Frogs can freeze without dying,",
"The world's smallest reptile was discovered in 2021 — it fits on a fingertip,",
"A cockroach can live for weeks without its head,",
"There's enough DNA in your body to stretch from the sun to Pluto and back — 17 times,",
"Some fish cough to clear their gills,",
"You can hear a blue whale’s heartbeat from 2 miles away,",
"Jellyfish are 95% water,",
"Humans glow in the dark — it’s just too faint for our eyes to see,",
"The M’s in M&M’s stand for Mars and Murrie,",
"Bees can recognize human faces,",
"A giraffe's neck has the same number of bones as a human's — just longer,",
"There's a planet made of diamond called 55 Cancri e,",
"Rain has a smell — it's called petrichor,",
"Spiders can’t fly, but some can glide using webs like parachutes,",
"Sharks are the only fish that can blink with both eyes,",
"Goats have rectangular pupils,",
"The longest hiccuping spree lasted 68 years,",
"Some worms will eat themselves if they can’t find food,",
"The inventor of the frisbee was turned into a frisbee after he died,",
"Dragonflies can see in all directions at once,",
"Peanuts are not actually nuts — they’re legumes,",
"A small amount of chocolate can kill a dog,",
"Elephants can’t jump,",
"Humans can survive without a stomach or spleen, but not without a liver,",
"Pluto technically isn’t always the farthest planet — sometimes Neptune is,",
"There’s a species of jellyfish that’s biologically immortal,",
"Most lipsticks contain fish scales,",
"An ostrich’s eye is bigger than its brain,",
"A day on Mercury lasts 1,408 hours,",
"There's a species of fungus that turns ants into zombies,",
"Ants don’t have lungs — they breathe through holes in their bodies,",
"One teaspoon of a neutron star would weigh about 6 billion tons,",
"Slugs have four noses,",
"Humans are bioluminescent but the light is 1,000 times weaker than our eyes can detect,",
"Saturn’s moon Titan has a thick atmosphere and liquid lakes of methane,",
"An octopus can regrow a lost arm in months,",
"Some frogs can be frozen solid and thawed later without dying,",
"Vending machines are more deadly than sharks,",
"There's a mushroom that glows in the dark,",
"Apples, potatoes, and onions all taste the same when your nose is plugged,",
"The word 'robot' comes from a Czech word meaning 'forced labor',",
"The moon has moonquakes — similar to earthquakes,",
"There’s a spider that can catapult itself through the air,",
"Rats can laugh — they emit high-pitched giggles when tickled,",
"A bolt of lightning contains enough energy to toast 100,000 slices of bread,",
"Some octopuses collect shiny objects to decorate their dens,",
"A day on Earth used to be only 18 hours long,",
"Starfish can regenerate their arms — and sometimes their entire body,",
"Your stomach gets a new lining every few days to avoid digesting itself,",

]

@client.on(events.NewMessage(pattern=r"^\$fact$"))
async def fact_cmd(event):
    await event.reply(f"🧠 **Fun Fact:**\n\n{random.choice(fun_facts)}")


# ✅ $define command
@client.on(events.NewMessage(pattern=r"^\$define\s+(.+)"))
async def define_cmd(event):
    word = event.pattern_match.group(1)
    await event.reply(f"📖 Searching for `{word}`...")

    try:
        url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
        response = requests.get(url)
        data = response.json()

        if isinstance(data, dict) and "title" in data:
            await event.reply("❌ No definition found.")
            return

        definition = data[0]["meanings"][0]["definitions"][0]["definition"]
        part_of_speech = data[0]["meanings"][0]["partOfSpeech"]

        await event.reply(f"**{word}** (*{part_of_speech}*)\n\n{definition}")

    except Exception as e:
        await event.reply(f"⚠️ Error:\n`{str(e)}`")
