# 392. Is Subsequence (Easy)

🔗 [LeetCode Link](https://leetcode.com/problems/is-subsequence/)

## 1. Problem Description

I am given two strings `s` and `t`. I have to return `True` if `s` is a **subsequence** of `t`, otherwise `False`. A subsequence is formed by deleting some characters (possibly none) from `t` without changing the order of the remaining characters.

- `s = "abc"`, `t = "ahbgdc"` → `true`
- `s = "axc"`, `t = "ahbgdc"` → `false`

Constraints: `0 <= s.length <= 100`, `0 <= t.length <= 10^4`, both contain only lowercase English letters. A follow-up asks how to handle many `s` strings checked against the same `t`.

## 2. How I Thought About It

- I need to find the characters of `s` inside `t` **in the same order**, but they do not have to be next to each other.
- I used **two pointers**: `i` points to the next character I still need from `s`, and `j` scans through `t`.
- If `s[i] == t[j]`, I found that character, so I move `i` forward. In every case I move `j` forward.
- If `i` reaches the end of `s`, every character was found in order, so the answer is `True`.
- The loop stops early if either string runs out. At the end I just check `i == len(s)`.

## 3. My Solution

```python
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i, j = 0, 0
        while i < len(s) and j < len(t):
            if s[i] == t[j]:
                i += 1
            j += 1
        return i == len(s)
```

## 4. Breakdown of My Code

| Line | What I did |
|------|------------|
| `i, j = 0, 0` | `i` is the position in `s`, `j` is the position in `t`. |
| `while i < len(s) and j < len(t)` | I continue while there is still something to match and something to search. |
| `if s[i] == t[j]: i += 1` | When the characters match, I matched one more character of `s`. |
| `j += 1` | I always move forward in `t`. |
| `return i == len(s)` | If I matched all of `s`, it is a subsequence. |

If `s` is empty, the loop never runs and `i == len(s)` is `0 == 0`, so it returns `True`. That is correct, because an empty string is a subsequence of any string.

**Dry run 1:** `s = "abc"`, `t = "ahbgdc"`
- `j=0`: `a == a`, `i=1`
- `j=1`: `h != b`
- `j=2`: `b == b`, `i=2`
- `j=3`: `g != c`
- `j=4`: `d != c`
- `j=5`: `c == c`, `i=3`
- `i == len(s)` → `True`

**Dry run 2:** `s = "axc"`, `t = "ahbgdc"`
- `a` matches at `j=0`, `i=1`
- `x` is never found in the rest of `t`, so `i` stays 1
- `j` reaches the end, `i != 3` → `False`

## 5. Complexity

- **Time:** `O(m)`, where `m = len(t)`. I walk through `t` once.
- **Space:** `O(1)`. Only two pointers.

## 6. Other Methods I Can Try

**Method 2: Iterator trick**
```python
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        it = iter(t)
        return all(ch in it for ch in s)
```
`ch in it` consumes the iterator until it finds `ch`, so the order is kept automatically. Short, but harder to read at first.

**Method 3: `str.find` with a start index**
```python
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        pos = 0
        for ch in s:
            pos = t.find(ch, pos)
            if pos == -1:
                return False
            pos += 1
        return True
```
For each character of `s`, I search for it in `t` starting after the last match.

**Method 4: Recursion**
```python
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if not s:
            return True
        if not t:
            return False
        if s[0] == t[0]:
            return self.isSubsequence(s[1:], t[1:])
        return self.isSubsequence(s, t[1:])
```
Clear logic, but slicing and recursion make it slow and can hit the recursion limit for long `t`.

**Method 5: Follow-up, many `s` strings (binary search)**

If I have to check millions of `s` strings against the same `t`, I preprocess `t` once into a dictionary: each character maps to the sorted list of its indices in `t`. For each `s`, I keep the last matched index and use `bisect_right` to find the next index of the needed character after it.

```python
from bisect import bisect_right
from collections import defaultdict

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        positions = defaultdict(list)
        for idx, ch in enumerate(t):
            positions[ch].append(idx)

        prev = -1
        for ch in s:
            lst = positions[ch]
            k = bisect_right(lst, prev)
            if k == len(lst):
                return False
            prev = lst[k]
        return True
```
Preprocessing is `O(m)` once, and each query costs `O(len(s) × log m)`. In a real follow-up scenario I would build `positions` once and reuse it.

**Method 6: Dynamic programming (LCS)**

Compute the longest common subsequence of `s` and `t`. If it equals `len(s)`, the answer is `True`. Time `O(n × m)`, which is overkill here.

## 7. What I Learned
- Two pointers work well when I need to match items in order without needing them to be adjacent.
- An empty `s` is always a subsequence, and my loop handles it naturally.
- For repeated queries on the same `t`, preprocessing the positions and using binary search is better.