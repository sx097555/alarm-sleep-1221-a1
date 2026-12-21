import os

LINE = "Sorry — my cat sat on the phone, found snooze with one paw, and has been running my mornings ever since. I just work here."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
