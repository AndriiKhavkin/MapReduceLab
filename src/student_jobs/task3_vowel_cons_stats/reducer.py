from src.core.job.reducer import Reducer

class VowelConsonantStatsReducer(Reducer):
    def reduce(self, key, values, emit):
        sum_v = 0
        sum_c = 0
        cnt = 0

        for v, c, n in values:
            sum_v += v
            sum_c += c
            cnt += n

        if cnt == 0:
            return

        avg_v = sum_v / cnt
        avg_c = sum_c / cnt
        total = avg_v + avg_c

        if total == 0:
            vowel_pct = 0.0
            cons_pct = 0.0
        else:
            vowel_pct = (avg_v / total) * 100.0
            cons_pct = (avg_c / total) * 100.0

        # Можна ще вивести avg_* якщо треба
        emit(key, f"{vowel_pct:.0f}% голосних, {cons_pct:.0f}% приголосних")
