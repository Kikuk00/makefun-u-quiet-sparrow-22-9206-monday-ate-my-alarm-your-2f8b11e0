import os

LINE = (
    "Sorry I'm late: my alarm resigned without notice, my cat sat on my keys "
    "like it pays rent, and I brushed my teeth with face wash. "
    "It's 8:04. Monday 3, me 0."
)

assert 1 <= len(LINE) <= 160, len(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
