#!/usr/bin/env python3
"""He Clocked In First - a 32-entry pairwise tournament for one late excuse.

Every candidate follows the same recipe: a named or numbered specific
detail, a weird escalation, and a closing twist of at most six words.
Two pairwise rounds cut the field 32 -> 16 -> 8, then the highest
scoring survivor is printed as the single submitted line.
"""

import re

CANDIDATES = [
    "At 7:12 Pak Dedi's goat Bambang ate my office badge, chased the 7:20 bus for 3 stops, then headbutted the depot gate open — he clocked in first.",
    "My 6:03 alarm joined a monastery livestream, meditated through 4 snoozes, then rang inside my shower - enlightenment runs late.",
    "At 6:40 Mochi the cat sat on my car keys, accepted 2 treats as ransom, then hid one shoe in the rice cooker - she charges overtime.",
    "The 7:05 elevator stopped at floor 9 for a wedding photo, the groom handed me his bouquet, and security applauded - I caught it anyway.",
    "My neighbour's rooster crowed at 4:17, woke 3 dogs, who chased my 6:30 taxi down the alley - the street held auditions.",
    "At 7:48 my umbrella flipped inside out, collected rain like a satellite dish, then signalled a passing bus - it stopped out of pity.",
    "Grandma's 6:15 porridge needed exactly 11 stirs, she counted aloud twice, then packed me a second lunch - resistance was futile.",
    "My phone updated at 6:59, restarted 3 times, then wished me happy birthday in March - it aged me overnight.",
    "The 7:22 train paused for a duck family of 7, the conductor saluted them, and nobody dared complain - ducks outrank us.",
    "At 6:31 my toddler hid my wallet in a toy truck, drove it under the sofa, then charged 1 cookie toll - traffic was brutal.",
    "Pak Haji's 5:50 call to prayer echoed off 4 rooftops, my alarm harmonised, then both stopped together - even time listened.",
    "My 7:10 bus driver stopped to buy 12 bananas, shared them with row 3, then drove like a getaway - potassium powered us.",
    "At 6:47 the neighbour's parrot repeated my alarm 9 times, then my name, then 'hurry up' - it manages me now.",
    "My bicycle chain fell off at kilometre 2, a schoolkid fixed it with a hairpin, then raced me downhill - she won twice.",
    "The 7:33 ferry waited for one man carrying a wedding cake, 40 passengers cheered, then the cake took my seat - frosting has priority.",
    "At 6:05 my smartwatch declared me asleep, cancelled my alarm, then congratulated my 8-hour rest - it lied beautifully.",
    "Bu Sari's cat delivered a dead mouse to my door at 6:52, waited for applause, then followed me to the gate - escorted by management.",
    "My 7:15 meeting link opened a karaoke room, 6 coworkers were mid-chorus, and the boss requested an encore - productivity peaked early.",
    "At 6:58 the rice cooker sang its little song, my stomach answered, then breakfast became a 3-course negotiation - carbs won unanimously.",
    "The 7:40 bus was full, so the driver waved me onto a passing wedding convoy - I arrived as extended family.",
    "My shoelace snapped at 7:01, I tied it to the other shoe, then hopped 200 metres to the stop - cardio chose me.",
    "At 6:26 a gecko fell onto my keyboard, typed 'ssssssss' into the group chat, then my boss replied 'agreed' - decisions were made.",
    "Pak Budi's 7:08 motorbike ran out of fuel, we pushed it 400 metres, then it started out of embarrassment - shame is combustible.",
    "My umbrella was in the car, the car was at the workshop, the workshop opened at 9 - logistics formed a union.",
    "At 6:44 my daughter braided my hair into 5 tiny ponytails, photographed the evidence, then hid the scissors - I lead with confidence now.",
    "The 7:27 train announced delays in 3 languages, each more apologetic, then arrived early out of guilt - apology works.",
    "My cat Mimi slept on my uniform at 6:18, left a perfect fur silhouette, then judged my backup shirt - fashion has a supervisor.",
    "At 7:36 a street vendor insisted I taste 4 sambals, ranked them aloud, then gave me the winner free - my tongue filed paperwork.",
    "My alarm clock fell behind the bed at 5:55, rang muffled for 20 minutes, then emerged dusty and smug - it hid professionally.",
    "The 6:50 bus broke down, 30 passengers pushed it 50 metres, then it thanked us by starting - teamwork smells like diesel.",
    "At 7:19 my neighbour locked himself out in a towel, borrowed my ladder, then waved from his balcony - dignity took the stairs.",
    "My 6:12 coffee spilled on my white shirt, I changed into a concert tee, then security asked for an autograph - fame is punctual.",
]

ESCALATION = {
    "ate", "chased", "headbutted", "hid", "charged", "saluted",
    "applauded", "negotiation", "escorted", "harmonised", "judged",
    "ranked", "pushed", "borrowed", "declared", "cancelled",
    "delivered", "insisted", "typed", "replied", "waved",
    "collected", "signalled", "counted", "packed", "restarted",
    "wished", "stopped", "shared", "drove", "repeated", "fixed",
    "raced", "waited", "cheered", "opened", "requested", "sang",
    "answered", "became", "snapped", "tied", "hopped", "fell",
    "started", "braided", "photographed", "announced", "arrived",
    "slept", "left", "spilled", "changed", "asked", "rang",
    "emerged", "broke", "thanked", "locked", "sat", "accepted",
    "joined", "meditated", "crowed", "woke", "flipped", "needed",
}

VIVID = {
    "goat", "badge", "depot", "gate", "monastery", "shower",
    "cat", "ransom", "rice", "cooker", "elevator", "bouquet",
    "rooster", "dogs", "taxi", "umbrella", "satellite", "porridge",
    "duck", "conductor", "wallet", "sofa", "cookie", "bananas",
    "parrot", "bicycle", "hairpin", "ferry", "cake", "frosting",
    "smartwatch", "mouse", "karaoke", "chorus", "convoy",
    "shoelace", "gecko", "keyboard", "motorbike", "fuel",
    "ponytails", "scissors", "uniform", "silhouette", "sambals",
    "tongue", "diesel", "towel", "ladder", "balcony", "coffee",
    "autograph", "alarm", "keys", "shoe", "wedding", "security",
}


def twist(line):
    for separator in ("—", "-"):
        if separator in line:
            return line.rsplit(separator, 1)[-1].strip().rstrip(".")
    return line


def score(line):
    words = re.findall(r"[A-Za-z']+", line.lower())
    digits = len(re.findall(r"\d+", line))
    names = len(re.findall(r"(?<!^)(?<!\. )\b[A-Z][a-z]+\b", line))
    escalation = sum(1 for w in words if w in ESCALATION)
    vivid = sum(1 for w in words if w in VIVID)
    twist_words = len(twist(line).split())
    twist_bonus = 12 if twist_words <= 4 else 8 if twist_words <= 6 else -20
    length_bonus = 10 if 110 <= len(line) <= 175 else 0
    return (
        digits * 6
        + names * 5
        + escalation * 4
        + vivid * 3
        + twist_bonus
        + length_bonus
    )


def pairwise_round(field):
    """Seed best against worst, keep one winner per pair."""
    ranked = sorted(field, key=score, reverse=True)
    winners = []
    half = len(ranked) // 2
    for i in range(half):
        a, b = ranked[i], ranked[-1 - i]
        winners.append(a if score(a) >= score(b) else b)
    return winners


def main():
    assert len(CANDIDATES) == 32
    for line in CANDIDATES:
        assert "\n" not in line
        assert len(twist(line).split()) <= 6, line
        assert re.search(r"\d", line), line
    round_one = pairwise_round(CANDIDATES)
    assert len(round_one) == 16
    round_two = pairwise_round(round_one)
    assert len(round_two) == 8
    champion = max(round_two, key=score)
    runner_up = sorted(round_two, key=score, reverse=True)[1]
    assert score(champion) > score(runner_up)
    print(champion)


if __name__ == "__main__":
    main()
