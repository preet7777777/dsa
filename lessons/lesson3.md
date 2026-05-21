# Lesson 3: Strings & NLP Applications

In Natural Language Processing (NLP), text is represented as strings. Before passing text to a neural network (like a Transformer), strings must be parsed, cleaned, and converted into numeric IDs (tokenized).

---

## 1. String Properties: Immutability in Python

In Python, strings are **immutable**. Once created, a string's characters cannot be changed in-place.

```python
s = "PyTorch"
# s[0] = "p"  # This raises a TypeError!
```

### The Complexity Impact
Every time you perform string manipulation (like concatenating `s1 + s2` or replacing characters), Python creates a **new string** in memory.
*   Concatenating strings of length $L$ in a loop $N$ times (`s += char`) has a time complexity of **$O(N^2)$** because it copies the string at every step.
*   **Best Practice**: Build a list of characters/substrings first, and join them at the end using `''.join(list)`. This takes **$O(N)$** time.

---

## 2. NLP Tokenization & String Matching

To train models on text, we must split strings into smaller pieces (tokens).

### Tokenization Algorithms
1.  **Word-level**: Splits by spaces. Failed by out-of-vocabulary words (e.g., "preprocessing" vs "preprocess").
2.  **Character-level**: Splits into individual letters. Very small vocabulary, but long sequence lengths.
3.  **Subword Tokenization (BPE / WordPiece)**: Used by modern LLMs (GPT, BERT). Splits common words into subwords (e.g., "annoyingly" -> `["annoying", "##ly"]`). Under the hood, this involves prefix trees (Tries) and string matching.

### Edit Distance (Levenshtein Distance)
Measures the minimum number of single-character operations (insertions, deletions, or substitutions) required to change one string into another. Used in automatic speech recognition (ASR) evaluation (Word Error Rate).

---

## 3. Complexity of Common String Operations

| Operation | Time Complexity | Notes |
| :--- | :--- | :--- |
| **Length Check** (`len(s)`) | $O(1)$ | Python stores string length in metadata. |
| **Access Character** (`s[i]`) | $O(1)$ | Array indexing under the hood. |
| **Concatenation** (`s1 + s2`) | $O(L_1 + L_2)$ | Copies both strings to a new memory block. |
| **Substring search** (`s1 in s2`) | $O(M \cdot N)$ | Average case is much faster (using algorithms like Boyer-Moore or KMP). |

---

## 📝 Practice Exercises

Open `lesson3_strings.py` to write your solutions for:
1.  **Count Vowels and Consonants**: Count vowels and consonants in an unsorted string.
2.  **Character Frequency**: Build a dictionary mapping each character to its occurrences count in $O(N)$ time.
3.  **Palindrome Check**: Check if a string reads the same backwards (ignoring casing and spaces) in $O(N)$ time and $O(1)$ space.
4.  **Anagram Check**: Check if two strings contain the exact same characters in different order.
