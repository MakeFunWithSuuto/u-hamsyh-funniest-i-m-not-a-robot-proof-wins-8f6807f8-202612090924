import os

ENTRY = "I'm human: I failed the traffic-light test four times, then apologized to the screen for arguing about whether the pole counts."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
