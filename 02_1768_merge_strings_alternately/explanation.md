# 1768. Merge Strings Alternately (Easy)

🔗 [LeetCode Link](https://leetcode.com/problems/merge-strings-alternately/)

## 1. Problem Description

I am given two strings `word1` and `word2`. I have to merge them by adding letters in alternating order, starting with `word1`. If one string is longer, I append its extra letters to the end. I return the merged string.

- `"abc"`, `"pqr"` → `"apbqcr"`
- `"ab"`, `"pqrs"` → `"apbqrs"`
- `"abcd"`, `"pq"` → `"apbqcd"`

Constraints: `1 <= word1.length, word2.length <= 100`, lowercase English letters only.

## 2. How I Thought About It

- I need to take one character from each word in turn, so I used **two pointers**, `i` for `word1` and `j` for `word2`.
- I keep going while **both** words still have characters left.
- When one word runs out, the rest of the other word just goes to the end. A slice like `word1[i:]` gives exactly that leftover, and if nothing is left it is an empty string, so no `if` check is needed.
- I collected characters in a list and joined once at the end, because repeated string concatenation is slower in Python.

## 3. My Solution

```python
def mergeAlternately(word1: str, word2: str) -> str:
    i = 0
    j = 0
    result = []
    while i < len(word1) and j < len(word2):
        result.append(word1[i])
        i += 1
        result.append(word2[j])
        j += 1
    result.append(word1[i:])
    result.append(word2[j:])
    return "".join(result)

word1 = 'abc'
word2 = 'pqr'
print(mergeAlternately(word1, word2))
```

## 4. Breakdown of My Code

| Line | What I did |
|------|------------|
| `i = 0`, `j = 0` | I started one pointer at the first character of each word. |
| `result = []` | I made a list to collect the output. |
| `while i < len(word1) and j < len(word2)` | I looped while both words still had characters. |
| `result.append(word1[i])`, `i += 1` | I took the next character from `word1` and moved its pointer. |
| `result.append(word2[j])`, `j += 1` | I did the same for `word2`. |
| `result.append(word1[i:])` | After the loop, I added whatever was left of `word1`. |
| `result.append(word2[j:])` | I did the same for `word2`. Only one of the two leftovers can be non-empty. |
| `return "".join(result)` | I joined the pieces into the final string. |

**Dry run 1 (equal length):** `word1 = "abc"`, `word2 = "pqr"`
- `i=0, j=0`: add `a`, `p`
- `i=1, j=1`: add `b`, `q`
- `i=2, j=2`: add `c`, `r`
- Leftovers are both `""`. Result: `"apbqcr"`

**Dry run 2 (word2 longer):** `word1 = "ab"`, `word2 = "pqrs"`
- Loop adds `a, p, b, q`, then stops because `i = 2`.
- `word1[2:] = ""`, `word2[2:] = "rs"` → append `"rs"`
- Result: `"apbqrs"`

**Dry run 3 (word1 longer):** `word1 = "abcd"`, `word2 = "pq"`
- Loop adds `a, p, b, q`, then stops because `j = 2`.
- `word1[2:] = "cd"` is appended.
- Result: `"apbqcd"`

## 5. Complexity

- **Time:** `O(n + m)`. I visit and add each character once.
- **Space:** `O(n + m)` for the result list and the final string.
- Using a list with `"".join()` keeps it linear, while `result += char` in a loop can be slower.

## 6. Other Methods I Can Try

**Method 2: `zip_longest`**
```python
from itertools import zip_longest

def mergeAlternately(word1: str, word2: str) -> str:
    return "".join(a + b for a, b in zip_longest(word1, word2, fillvalue=""))
```

**Method 3: One loop up to the longer length**
```python
def mergeAlternately(word1: str, word2: str) -> str:
    result = []
    for k in range(max(len(word1), len(word2))):
        if k < len(word1):
            result.append(word1[k])
        if k < len(word2):
            result.append(word2[k])
    return "".join(result)
```

**Method 4: `zip` + leftover slice**
```python
def mergeAlternately(word1: str, word2: str) -> str:
    n = min(len(word1), len(word2))
    merged = "".join(a + b for a, b in zip(word1, word2))
    return merged + word1[n:] + word2[n:]
```

**Method 5: One loop that runs while either word has characters**
```python
def mergeAlternately(word1: str, word2: str) -> str:
    i = j = 0
    result = []
    while i < len(word1) or j < len(word2):
        if i < len(word1):
            result.append(word1[i])
            i += 1
        if j < len(word2):
            result.append(word2[j])
            j += 1
    return "".join(result)
```

## 7. What I Learned
- Two pointers work well when I walk through two sequences together.
- A slice past the end gives an empty string, so leftovers need no special check.
- Build with a list and `"".join()` instead of repeated `+=`.