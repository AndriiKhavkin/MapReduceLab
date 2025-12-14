import re
from src.core.job.mapper import Mapper

WORD_RE = re.compile(r"[A-Za-zА-Яа-яІіЇїЄєҐґ']+")

class LongWordsMapper(Mapper):
    def map(self, record, emit):
        text = str(record).lower()
        for word in WORD_RE.findall(text):
            if len(word) > 5:
                emit(word, 1)

