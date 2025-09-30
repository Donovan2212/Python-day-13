import requests

parameters = {
    "amount": 30,
    "type": "boolean",
}

response = requests.get(
    "https://opentdb.com/api.php?amount=30&category=15&type=boolean",
    params= parameters
)
response.raise_for_status()
data = response.json()
question_data = data["results"]

# question_data = [
#     {
#     "response_code": 0,
#     "results": [
#     {
#         "type": "boolean",
#         "difficulty": "medium",
#         "category": "Entertainment: Video Games",
#          "question": "A cancelled Call Of Duty title would have taken place in ancient Rome.",
#         "correct_answer": "True",
#          "incorrect_answers": ["False"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "Nintendo&#039;s Luigi was originally just called Green Mario?",
#         "correct_answer": "False",
#         "incorrect_answers": ["True"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "Doki Doki Literature Club was developed in Japan.",
#         "correct_answer": "False",
#         "incorrect_answers": ["True"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "The Mann Co. Store from Team Fortress 2 has the slogan &quot;We hire mercenaries and get in fights&quot;.",
#         "correct_answer": "False",
#         "incorrect_answers": ["True"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "In &quot;Undertale&quot;, the main character of the game is Sans.",
#         "correct_answer": "False",
#         "incorrect_answers": ["True"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "Niko Bellic is the protagonist of Grand Theft Auto IV.", "correct_answer": "True",
#         "incorrect_answers": ["False"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "medium",
#         "category": "Entertainment: Video Games",
#         "question": "In &quot;Mother 3,&quot; the bird on the Ultimate Chimera&#039;s head is there only for decoration.",
#         "correct_answer": "False",
#         "incorrect_answers": ["True"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "medium",
#         "category": "Entertainment: Video Games",
#         "question": "During pre-production of &quot;Super Mario Bros.&quot;, Mario originally was meant to shoot bullets.",
#         "correct_answer": "True",
#         "incorrect_answers": ["False"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "In Team Fortress 2, being disguised as a scout or medic results in a speed boost.",
#         "correct_answer": "False",
#         "incorrect_answers": ["True"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "In the game &quot;Subnautica&quot;, a &quot;Spadefish&quot; will attack you.",
#         "correct_answer": "False",
#         "incorrect_answers": ["True"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "In &quot;Mario Kart 64&quot;, Waluigi is a playable character.",
#         "correct_answer": "False",
#         "incorrect_answers": ["True"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "medium",
#         "category": "Entertainment: Video Games",
#         "question": "The game Garry&#039;s Mod originally took assets and codes from the popular Half Life 2 mod JBmod.",
#         "correct_answer": "True",
#         "incorrect_answers": ["False"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "In Pok&eacute;mon, Arbok evolves into Seviper.",
#         "correct_answer": "False",
#         "incorrect_answers": ["True"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "Each piece in Tetris is called a tetris.",
#         "correct_answer": "False",
#         "incorrect_answers": ["True"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "hard",
#         "category": "Entertainment: Video Games",
#         "question": "The names of Roxas&#039;s Keyblades in Kingdom Hearts are &quot;Oathkeeper&quot; and &quot;Oblivion&quot;.",
#         "correct_answer": "True",
#         "incorrect_answers": ["False"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "In &quot;Super Mario 3D World&quot;, the Double Cherry power-up originated from a developer accidentally making two characters controllable.",
#         "correct_answer": "True",
#         "incorrect_answers": ["False"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "The names of Tom Nook&#039;s cousins in the Animal Crossing franchise are named &quot;Timmy&quot; and &quot;Jimmy&quot;.",
#         "correct_answer": "False",
#         "incorrect_answers": ["True"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "The game &quot;Pocket Morty&quot; has a Morty called &quot;Pocket Mortys Morty&quot;?",
#         "correct_answer": "True",
#         "incorrect_answers": ["False"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "&quot;Metal Gear Solid 3: Snake Eater&quot; was released in 2004.",
#         "correct_answer": "True",
#         "incorrect_answers": ["False"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "In Until Dawn, both characters Sam and Mike cannot be killed under any means until the final chapter of the game.",
#         "correct_answer": "True",
#         "incorrect_answers": ["False"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "Solid Snake is actually a clone from the DNA of Big Boss in the Metal Gear Solid series&#039; history.",
#         "correct_answer": "True",
#         "incorrect_answers": ["False"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "The main antagonist in the videogame Saints Row IV is an entity known as The Mastermind.",
#         "correct_answer": "False",
#         "incorrect_answers": ["True"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "Faust is a playable character in &quot;Guilty Gear Xrd Revelator&quot;.",
#         "correct_answer": "True",
#         "incorrect_answers": ["False"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "In &quot;Tony Hawk&#039;s Underground&quot;, the main character&#039;s friend turned rival is named &quot;Jeff Sampson&quot;",
#         "correct_answer": "False",
#         "incorrect_answers": ["True"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "In the Super Mario series, the character Pauline is a Princess like Princess Peach.",
#         "correct_answer": "False",
#         "incorrect_answers": ["True"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "medium",
#         "category": "Entertainment: Video Games",
#         "question": "In Half-Life 2, if you play the zombies&#039; speech in reverse, they actually speak coherent English.",
#         "correct_answer": "True",
#         "incorrect_answers": ["False"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "medium",
#         "category": "Entertainment: Video Games",
#         "question": "As of February 2019, the &quot;Donkey Kong Country&quot; series only had released five games (not counting remakes or ports).",
#         "correct_answer": "True",
#         "incorrect_answers": ["False"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "In &quot;Super Mario 64&quot;, collecting 100 coins on a level will give you a 1-UP.",
#         "correct_answer": "False",
#         "incorrect_answers": ["True"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "The game &quot;Battlefield 1&quot; takes place during World War I.",
#         "correct_answer": "True",
#         "incorrect_answers": ["False"]
#     },
#     {
#         "type": "boolean",
#         "difficulty": "easy",
#         "category": "Entertainment: Video Games",
#         "question": "There are 6 legendary cards in &quot;Clash Royale&quot;.",
#         "correct_answer": "False",
#         "incorrect_answers": ["True"]
#      }
#     ]
#     }
# ]
