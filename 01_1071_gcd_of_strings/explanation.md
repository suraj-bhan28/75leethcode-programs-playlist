# 1071. Greatest Common Divisor of Strings (Easy)

🔗 [LeetCode Link](https://leetcode.com/problems/greatest-common-divisor-of-strings/)

## 1. My Solution

```python
class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        l1 = len(str1)
        l2 = len(str2)
        for i in range(min(l1, l2), 0, -1):
            if l1 % i == 0 and l2 % i == 0:
                t1 = l1 // i
                t2 = l2 // i
                if str1[:i] * t1 == str1 and str1[:i] * t2 == str2:
                    return str1[:i]
        return ""
```

## 2. Breakdown

| Line | What it does |
|------|--------------|
| `l1, l2 = len(...)` | Stores the lengths of both strings. |
| `for i in range(min(l1,l2), 0, -1)` | Tries every possible answer length from largest to smallest. The first match is the greatest. |
| `if l1 % i == 0 and l2 % i == 0` | The answer must fit a whole number of times into both strings, so `i` must divide both lengths. |
| `t1 = l1 // i`, `t2 = l2 // i` | How many times the candidate repeats to rebuild each string. |
| `str1[:i] * t1 == str1 and str1[:i] * t2 == str2` | Repeat the candidate and check that it rebuilds both strings exactly. |
| `return str1[:i]` | First valid candidate is the largest, so return it. |
| `return ""` | No valid candidate exists. |

**Dry run 1:** `str1 = "ABABAB"`, `str2 = "ABAB"`
- `i=4`: 6 % 4 ≠ 0, skip
- `i=3`: 4 % 3 ≠ 0, skip
- `i=2`: both divisible, `"AB"*3 = "ABABAB"` ✅, `"AB"*2 = "ABAB"` ✅ → return `"AB"`

**Dry run 2:** `str1 = "LEET"`, `str2 = "CODE"`
- `i=4`: divisible, but `"LEET" != "CODE"` ❌
- `i=3`: skip
- `i=2`: `"LELE" != "LEET"` ❌
- `i=1`: `"LLLL" != "LEET"` ❌
- Return `""`

## 3. Problem Description

A string `t` divides `s` if `s = t + t + ... + t`. Given `str1` and `str2`, return the largest string `x` that divides both.

- `"ABCABC"`, `"ABC"` → `"ABC"`
- `"ABABAB"`, `"ABAB"` → `"AB"`
- `"LEET"`, `"CODE"` → `""`

Constraints: lengths up to 1000, uppercase English letters only.

## 4. Intuition

- The answer is a **prefix** of both strings.
- Its length must divide both lengths, so it is a common divisor of `l1` and `l2`.
- My approach is brute force with a filter: try lengths from big to small, skip those that don't divide both lengths, and verify the rest.

## 5. Complexity

- **Time:** `O(min(n,m) × (n+m))` worst case. Faster in practice because only common divisors of the lengths get verified.
- **Space:** `O(n+m)` for the temporary repeated strings.

## 6. More Methods to Try

**Method 2: Concatenation trick + math GCD (optimal)**

If a common divisor string exists, then `str1 + str2 == str2 + str1`. The answer's length is `gcd(l1, l2)`.

```python
from math import gcd

class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if str1 + str2 != str2 + str1:
            return ""
        return str1[:gcd(len(str1), len(str2))]
```

Time `O(n+m)`, Space `O(n+m)`.

**Method 3: Euclidean algorithm on strings (recursion)**

```python
class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if len(str1) < len(str2):
            str1, str2 = str2, str1
        if not str2:
            return str1
        if str1[:len(str2)] != str2:
            return ""
        return self.gcdOfStrings(str1[len(str2):], str2)
```

**Method 4: Loop only over divisors of `gcd(l1, l2)`**

Compute `g = gcd(l1, l2)` and check only the divisors of `g`, from large to small. This is your approach with fewer candidates.