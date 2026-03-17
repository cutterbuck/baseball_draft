import random
import time

# This is the list of all team names, ordered by last season's standings
# (best team first, worst team last).
last_season = [
    "Tainted Samples",
    "P-Bombs",
    "Joy's Boys",
    "Double Trouble",
    "Frinkers",
    "En Ell Ownlees",
    "Baggage Handlers",
    "Co-Ed Softballers",
    "Touchin' It",
]

# This gives worse teams MORE entries in the lottery, so they have a better
# chance of getting an earlier draft pick. The 1st-place team gets only 1
# entry, the 2nd-place team gets 2, and so on — the last-place team gets 9
# entries, giving them the best odds of being drawn first.
all_names = []
num = 1
for team in last_season:
    all_names += num * [team]
    num += 1

# Shuffle all the entries randomly to mix them up.
random.shuffle(all_names)
draft_order = []

# Pick teams one at a time from the shuffled lottery pool. If a team has
# already been picked, skip it and draw again. This continues until every
# team has been assigned a draft position. Teams with more entries in the
# pool are more likely to be drawn earlier.
while len(set(draft_order)) < len(last_season):
    random_name = random.choice(all_names)
    if random_name not in draft_order:
        draft_order.append(random_name)
        continue

# Display the final draft order one team at a time, with a 3-second pause
# between each reveal for suspense.
print("Running draft...")
for team in draft_order:
    time.sleep(3)
    print(str(draft_order.index(team) + 1) + ".", team)
