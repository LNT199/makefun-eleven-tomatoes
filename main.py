import os

ENTRY = "Sorry I'm late — Dad rang to show me his tomato plant, and I couldn't hang up until he'd introduced all eleven tomatoes by name."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
