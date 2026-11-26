"""Write the one-line excuse for the make.fun bounty.
The entry is a single hurried text a gamer sends the boss
to skip work during GTA 6 launch week, within the gate:
one line, at most 20 words, at most 140 characters.
The excuse is a boring, specific, almost-believable detail:
the work laptop is stuck inside a broken lift.
"""

import os

ENTRY = "Sorry, my building's lift broke with my laptop in it, they're fixing it tomorrow."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
