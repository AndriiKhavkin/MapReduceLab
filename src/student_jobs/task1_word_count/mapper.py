import re
from src.core.job.mapper import Mapper

WORD_RE = re.compile(r"[A-Za-zА-Яа-яІіЇїЄєҐґ0-9']+")

class WordCountCleanMapper(Mapper):
    def map(self, record, emit):
        text = str(record).lower()
        for token in WORD_RE.findall(text):
            emit(token, 1)

