from pathlib import Path
import re
import matplotlib.pyplot as plt

INPUT = Path("data/output/task3/part-00000.txt")

lengths = []
vowels = []
consonants = []

# Приклад рядка:
# 10    41% голосних, 59% приголосних
pattern = re.compile(r"^(\d+)\t(\d+)%\s+голосних,\s+(\d+)%\s+приголосних$")

with INPUT.open("r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        m = pattern.match(line)
        if not m:
            continue
        L = int(m.group(1))
        v = int(m.group(2))
        c = int(m.group(3))
        lengths.append(L)
        vowels.append(v)
        consonants.append(c)

# Сортуємо по довжині слова
idx = sorted(range(len(lengths)), key=lambda i: lengths[i])
lengths = [lengths[i] for i in idx]
vowels = [vowels[i] for i in idx]
consonants = [consonants[i] for i in idx]

plt.figure(figsize=(10, 6))
plt.plot(lengths, vowels, marker="o", label="% vowels")
plt.plot(lengths, consonants, marker="o", label="% consonants")
plt.title("Task 3: Vowels vs Consonants share by word length")
plt.xlabel("Word length")
plt.ylabel("Percent (%)")
plt.ylim(0, 100)
plt.grid(True, linestyle="--", linewidth=0.5)
plt.legend()
plt.tight_layout()
plt.savefig("images/task3_vowels_consonants.png", dpi=150)
plt.show()
