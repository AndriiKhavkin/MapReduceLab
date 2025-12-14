import re
from src.core.job.mapper import Mapper

# Беремо тільки слова з букв (укр + англ)
WORD_RE = re.compile(r"[A-Za-zА-Яа-яІіЇїЄєҐґ']+")

UA_VOWELS = set("аеєиіїоуюя")
EN_VOWELS = set("aeiouy")
VOWELS = UA_VOWELS | EN_VOWELS

class VowelConsonantStatsMapper(Mapper):
    def map(self, record, emit):
        text = str(record).lower()
        for word in WORD_RE.findall(text):
            # якщо треба ігнорити 1-літерні — можеш додати: if len(word) < 2: continue
            v = sum(1 for ch in word if ch in VOWELS)
            c = sum(1 for ch in word if ch.isalpha() and ch not in VOWELS)

            # ключ = довжина слова
            # значення = (vowels, consonants, count_words)
            emit(len(word), (v, c, 1))
