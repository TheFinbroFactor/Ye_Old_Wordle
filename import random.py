import random

# Obscure word list
WORD_LIST = [
    "yclep", "quoth", "whilk", "clepe", "hight", "eftso", "shoon",
    "swith", "yblent", "bruit", "crwth", "dwale", "smaze", "stour",
    "grith", "kedge", "snath", "thole", "yarer", "zanys",
    "agone", "aheap", "alack", "bepat", "blate", "clomb", "drent",
    "emmet", "fayne", "garth", "glede", "gnarr", "gloze", "halsy",
    "kelpy", "kiths", "loury", "mense", "neafe", "ousel", "peart",
    "queme", "reame", "skelf", "twyer", "unwon", "wheft", "wrate",
    "ycond", "yclee"
]

# Definitions dictionary
DEFINITIONS = {
    "YCLEP": "called or named",
    "QUOTH": "said (archaic)",
    "WHILK": "which (archaic/Scottish)",
    "CLEPE": "to call or name",
    "HIGHT": "was called or named",
    "EFTSO": "soon after",
    "SHOON": "old plural of shoe",
    "SWITH": "quickly or immediately",
    "YBLENT": "blinded or confused",
    "BRUIT": "a rumor or report",
    "CRWTH": "an ancient musical instrument",
    "DWALE": "deadly nightshade",
    "SMAZE": "to stupefy",
    "STOUR": "dust or battle turmoil",
    "GRITH": "peace or sanctuary",
    "KEDGE": "to move a boat using an anchor",
    "SNATH": "handle of a scythe",
    "THOLE": "to endure or suffer",
    "YARER": "more agile or ready",
    "ZANYS": "old form of zanies (fools)",
    "AGONE": "ago or past",
    "AHEAP": "in a heap",
    "ALACK": "expression of sorrow",
    "BEPAT": "to pat lightly",
    "BLATE": "shy or timid",
    "CLOMB": "past tense of climb",
    "DRENT": "drowned",
    "EMMET": "ant (dialect)",
    "FAYNE": "glad or willing",
    "GARTH": "yard or enclosure",
    "GLEDE": "glowing coal",
    "GNARR": "knot in wood",
    "GLOZE": "to flatter or deceive",
    "HALSY": "to embrace",
    "KELPY": "relating to a water spirit",
    "KITHS": "friends or acquaintances",
    "LOURY": "gloomy or sullen",
    "MENSE": "honor or dignity",
    "NEAFE": "fist",
    "OUSEL": "blackbird",
    "PEART": "lively or cheerful",
    "QUEME": "to please",
    "REAME": "to widen or open",
    "SKELF": "splinter",
    "TWYER": "metal pipe or nozzle",
    "UNWON": "unusual or strange",
    "WHEFT": "a slight puff of air",
    "WRATE": "archaic past of write",
    "YCOND": "learned or studied",
    "YCLEE": "variant of yclep (called/named)"
}

def choose_word():
    return random.choice(WORD_LIST).upper()

def validate_guess(guess):
    return len(guess) == 5 and guess.isalpha()

def get_feedback(guess, target):
    guess = guess.upper()
    target = target.upper()

    feedback = []
    target_letters = list(target)

    # First pass: greens
    for i in range(5):
        if guess[i] == target[i]:
            feedback.append('🟩' + guess[i])
            target_letters[i] = None
        else:
            feedback.append(None)

    # Second pass: yellows and grays
    for i in range(5):
        if feedback[i] is None:
            if guess[i] in target_letters:
                feedback[i] = '🟨' + guess[i]
                target_letters[target_letters.index(guess[i])] = None
            else:
                feedback[i] = '⬜' + guess[i]

    return " ".join(feedback)

def play_wordle():
    target_word = choose_word()
    attempts = 6

    print("Welcome to Obscure Wordle!")
    print("Guess the rare 5-letter word. You have 6 attempts.\n")

    for attempt in range(1, attempts + 1):
        guess = input(f"Attempt {attempt}/{attempts}: ").strip().upper()

        if not validate_guess(guess):
            print("❌ Invalid guess. Enter a 5-letter word.\n")
            continue

        feedback = get_feedback(guess, target_word)
        print(feedback + "\n")

        if guess == target_word:
            print(f"🎉 You got it in {attempt} tries!")
            print(f"📖 Definition: {DEFINITIONS.get(target_word, 'Unknown')}")
            break
    else:
        print(f"💡 The word was: {target_word}")
        print(f"📖 Definition: {DEFINITIONS.get(target_word, 'Unknown')}")

if __name__ == "__main__":
    play_wordle()