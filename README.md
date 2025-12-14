# Laboratory Work №2

## MapReduce. Custom Map and Reduce Jobs

This repository contains the implementation of **Laboratory Work №2** for the *Big Data* course.
The purpose of this laboratory work is to gain practical experience with the **MapReduce paradigm** by implementing custom **Map** and **Reduce** functions for text analysis tasks.

---

## 📌 Objectives

The laboratory work consists of three main tasks:

1. Counting words with punctuation cleaning
2. Counting words whose length is greater than 5 characters
3. Analyzing the ratio of vowels and consonants depending on word length

Each task is implemented as a separate MapReduce job.

---

## 🛠️ Project Structure

```
BigData/
├── data/
│   ├── input/                # Input text files
│   └── output/               # MapReduce results
│       ├── task1/
│       ├── task2/
│       └── task3/
├── src/
│   ├── cli/                  # Command-line interface
│   ├── core/                 # Core MapReduce logic
│   └── student_jobs/
│       ├── task1_word_count/
│       ├── task2_long_words/
│       └── task3_vowel_cons_stats/
├── requirements.txt
└── README.md
```

---

## ▶️ Running MapReduce Jobs

All MapReduce jobs are executed using the following general command:

```bash
python -m src.cli.main run --workers 2 --reducers 2 --input data/input --output <output_path> --job <mapper>,<reducer>
```

⚠️ **Important:** before running a job, make sure that the output directory does not already exist.

---

## 🧪 Task 1 — Word Count with Punctuation Cleaning

### Description

This task calculates how many times each word appears in the input text.
Before counting, the text is normalized:

* all characters are converted to lowercase
* punctuation symbols are removed

### MapReduce Logic

* **Mapper:** extracts clean words and emits `(word, 1)`
* **Reducer:** sums all values for each word

### Run Command

```bash
python -m src.cli.main run --workers 2 --reducers 2 \
--input data/input \
--output data/output/task1 \
--job src.student_jobs.task1_word_count.mapper:WordCountCleanMapper,src.student_jobs.task1_word_count.reducer:WordCountCleanReducer
```

### Output Format

```
word    count
```

### Visualization

The following figure shows the **Top-15 most frequent words** after punctuation cleaning:

![Task 1 – Top-15 Word Frequency](images/task1_top_words.png)

---

## 🧪 Task 2 — Counting Words with Length > 5

### Description

In this task, only words whose length is greater than 5 characters are considered.
The goal is to analyze frequently used long words in the text.

### MapReduce Logic

* **Mapper:** filters words by length (`len(word) > 5`) and emits `(word, 1)`
* **Reducer:** aggregates word frequencies

### Run Command

```bash
python -m src.cli.main run --workers 2 --reducers 2 \
--input data/input \
--output data/output/task2 \
--job src.student_jobs.task2_long_words.mapper:LongWordsMapper,src.student_jobs.task2_long_words.reducer:LongWordsReducer
```

### Output Format

```
longword    count
```

### Visualization

The following figure illustrates the **Top-15 most frequent long words**:

![Task 2 – Long Words Frequency](images/task2_long_words.png)

---

## 🧪 Task 3 — Vowels and Consonants Ratio by Word Length

### Description

This task analyzes linguistic properties of the text.
For each word length, the following statistics are computed:

* average number of vowels
* average number of consonants
* percentage ratio of vowels to consonants

### MapReduce Logic

* **Mapper:** counts vowels and consonants for each word and groups data by word length
* **Reducer:** calculates average values and percentage ratios

### Run Command

```bash
python -m src.cli.main run --workers 2 --reducers 2 \
--input data/input \
--output data/output/task3 \
--job src.student_jobs.task3_vowel_cons_stats.mapper:VowelConsonantStatsMapper,src.student_jobs.task3_vowel_cons_stats.reducer:VowelConsonantStatsReducer
```

### Output Example

```
5    40% голосних, 60% приголосних
6    42% голосних, 58% приголосних
```

### Visualization

The following plot shows the **distribution of vowels and consonants (%) depending on word length**:

![Task 3 – Vowels vs Consonants](images/task3_vowels_consonants.png)

---

## 📊 Analysis and Observations

Based on the obtained results, the following observations can be made:

* the most frequent words in the text are functional words and domain-specific terms
* long words occur less frequently but carry higher semantic value
* the ratio of vowels to consonants remains relatively stable for medium and long words, converging to approximately 40% vowels and 60% consonants

---

## ✅ Conclusion

This laboratory work demonstrates a practical implementation of the MapReduce programming model for text processing tasks.
Custom Map and Reduce functions were successfully developed, and the obtained results were further analyzed using data visualization techniques.

---

**Author:**
Student of NTUU "Igor Sikorsky Kyiv Polytechnic Institute"
Andrii Khavkin TR-52mp
Big Data Course
