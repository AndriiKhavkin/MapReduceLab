from pathlib import Path
import matplotlib.pyplot as plt

INPUT = Path("data/output/task1/part-00000.txt")
TOP_N = 15

pairs = []
with INPUT.open("r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        word, cnt = line.split("\t")
        pairs.append((word, int(cnt)))

pairs.sort(key=lambda x: x[1], reverse=True)
top = pairs[:TOP_N]

words = [w for w, _ in top][::-1]
counts = [c for _, c in top][::-1]

plt.figure(figsize=(10, 6))
plt.barh(words, counts)
plt.title(f"Top-{TOP_N} tokens (Task 1)")
plt.xlabel("Count")
plt.tight_layout()
plt.savefig("images/task1_top_words.png", dpi=150)
plt.show()
