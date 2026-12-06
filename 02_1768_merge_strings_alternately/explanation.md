# 1768. Merge Strings Alternately (Easy)

🔗 [LeetCode Link](https://leetcode.com/problems/merge-strings-alternately/)

## 1. My Solution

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

## 2. Breakdown

| Line | What it does |
|------|--------------|
| `i = 0`, `j = 0` | Two pointers, one for each word, both starting at the first character. |
| `result = []` | A list to collect the output. Appending to a list and joining once at the end is faster than repeatedly doing `string + string`. |
| `while i < len(word1) and j < len(word2)` | Keep going as long as **both** words still have characters left. |
| `result.append(word1[i])`, `i += 1` | Take the next character from `word1`, then move its pointer forward. |
| `result.append(word2[j])`, `j += 1` | Take the next character from `word2`, then move its pointer forward. |
| `result.append(word1[i:])` | After the loop, add whatever is left of `word1` (an empty string if nothing is left). |
| `result.append(word2[j:])` | Same for `word2`. Only one of these two leftovers can be non-empty. |
| `return "".join(result)` | Joins all the pieces in the list into one final string. |

**Dry run 1 (equal length):** `word1 = "abc"`, `word2 = "pqr"`
- `i=0, j=0`: add `a`, add `p` → `[a, p]`
- `i=1, j=1`: add `b`, add `q` → `[a, p, b, q]`
- `i=2, j=2`: add `c`, add `r` → `[a, p, b, q, c, r]`
- Now `i=3, j=3`, loop ends. `word1[3:]` and `word2[3:]` are both `""`.
- Result: `"apbqcr"`

**Dry run 2 (word2 longer):** `word1 = "ab"`, `word2 = "pqrs"`
- `i=0, j=0`: add `a`, `p`
- `i=1, j=1`: add `b`, `q`
- Now `i=2`, so the loop stops (word1 is finished).
- `word1[2:] = ""`, `word2[2:] = "rs"` → append `"rs"`
- Result: `"apbqrs"`

**Dry run 3 (word1 longer):** `word1 = "abcd"`, `word2 = "pq"`
- Loop adds `a, p, b, q`, then stops because `j = 2`.
- `word1[2:] = "cd"` is appended, `word2[2:] = ""`.
- Result: `"apbqcd"`

## 3. Problem Description

You are given two strings `word1` and `word2`. Merge them by adding letters in alternating order, starting with `word1`. If one string is longer than the other, append the extra letters of the longer string to the end of the merged string. Return the merged string.

- `"abc"`, `"pqr"` → `"apbqcr"`
- `"ab"`, `"pqrs"` → `"apbqrs"`
- `"abcd"`, `"pq"` → `"apbqcd"`

Constraints: `1 <= word1.length, word2.length <= 100`, lowercase English letters only.

## 4. Intuition

- Think of it like zipping two sides of a jacket: take one tooth from each side, alternating, until one side runs out.
- Use **two pointers**, one per string. Take one character from each in turn.
- When the shorter string is exhausted, the rest of the longer string is simply copied to the end.
- Slicing (`word1[i:]`) handles the leftover elegantly: if nothing is left, the slice is empty and adds nothing, so no `if` check is needed.

## 5. Complexity

- **Time:** `O(n + m)`, where `n` and `m` are the lengths of the two words. Every character is visited and added exactly once.
- **Space:** `O(n + m)` for the result list and the final string.

Note: using a list and `"".join()` keeps this linear. Building the answer with `result += char` in a loop can be slower for large inputs because strings are immutable in Python.

## 6. More Methods to Try

**Method 2: `zip_longest`**

```python
from itertools import zip_longest

def mergeAlternately(word1: str, word2: str) -> str:
    return "".join(a + b for a, b in zip_longest(word1, word2, fillvalue=""))
```

`zip_longest` pairs characters and fills the missing ones with `""` when one word is shorter. Time `O(n + m)`, Space `O(n + m)`.

**Method 3: Loop up to the longer length**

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

Uses one index instead of two pointers. Time `O(n + m)`.

**Method 4: `zip` + leftover slice**

```python
def mergeAlternately(word1: str, word2: str) -> str:
    n = min(len(word1), len(word2))
    merged = "".join(a + b for a, b in zip(word1, word2))
    return merged + word1[n:] + word2[n:]
```

`zip` stops at the shorter word automatically, then the leftover is added using slices. This is a compact version of your own approach.

**Method 5: Two-pointer with `if/else` inside one loop**

```python
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i=0
        j=0
        result=[]
        while i<len(word1) and j<len(word2):
            result.append(word1[i])
            i+=1
            result.append(word2[j])
            j+=1
        result.append(word1[i:])
        result.append(word2[j:])
        return "".join(result)

```

Runs while **either** word has characters left, so no leftover step is needed.