# 1071. Greatest Common Divisor of Strings (Easy)

🔗 [LeetCode Link](https://leetcode.com/problems/greatest-common-divisor-of-strings/)

## 1. Problem Description

A string `t` divides a string `s` if `s = t + t + ... + t` (t repeated some number of times). I am given `str1` and `str2`, and I have to return the **largest** string `x` that divides both. If no such string exists, I return `""`.

- `"ABCABC"`, `"ABC"` → `"ABC"`
- `"ABABAB"`, `"ABAB"` → `"AB"`
- `"LEET"`, `"CODE"` → `""`

Constraints: lengths up to 1000, uppercase English letters only.

## 2. How I Thought About It

- If a string divides both words, it must be a **prefix** of both, because both are built by repeating it.
- Its length must fit a whole number of times into both strings, so the length has to divide both `len(str1)` and `len(str2)`.
- The answer can't be longer than the shorter string, so I start from `min(l1, l2)`.
- I try lengths from **largest to smallest**, so the first one that works is automatically the greatest.
- Before building any string, I check the cheap condition (`l1 % i == 0 and l2 % i == 0`) to skip useless lengths.

## 3. My Solution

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

## 4. Breakdown of My Code

| Line | What I did |
|------|------------|
| `l1 = len(str1)`, `l2 = len(str2)` | I stored both lengths. |
| `for i in range(min(l1, l2), 0, -1)` | I tried every possible answer length from largest to smallest. |
| `if l1 % i == 0 and l2 % i == 0` | I skipped any length that doesn't divide both lengths. |
| `t1 = l1 // i`, `t2 = l2 // i` | I worked out how many times the candidate must repeat to rebuild each string. |
| `str1[:i] * t1 == str1 and str1[:i] * t2 == str2` | I took the first `i` characters of `str1`, repeated them, and checked that they rebuild both strings exactly. |
| `return str1[:i]` | The first valid candidate is the largest, so I returned it. |
| `return ""` | If nothing worked, no common divisor string exists. |

**Dry run 1:** `str1 = "ABABAB"`, `str2 = "ABAB"`
- `i=4`: 6 % 4 ≠ 0, skip
- `i=3`: 4 % 3 ≠ 0, skip
- `i=2`: both divisible. `"AB"*3 = "ABABAB"` ✅ and `"AB"*2 = "ABAB"` ✅ → return `"AB"`

**Dry run 2:** `str1 = "LEET"`, `str2 = "CODE"`
- `i=4`: divisible, but `"LEET" != "CODE"` ❌
- `i=3`: skip
- `i=2`: `"LELE" != "LEET"` ❌
- `i=1`: `"LLLL" != "LEET"` ❌
- Return `""`

## 5. Complexity

- **Time:** `O(min(n,m) × (n+m))` in the worst case. It is faster in practice because only common divisors of the lengths reach the string check.
- **Space:** `O(n+m)` for the temporary repeated strings.

## 6. Other Methods I Can Try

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

Compute `g = gcd(l1, l2)` and check only the divisors of `g`, from large to small. This is my approach with fewer candidates.

## 7. What I Learned
- The answer's length must divide both lengths, which turns the problem into a GCD problem.
- Searching from largest to smallest means the first match is the best one.
- `str1 + str2 == str2 + str1` is a neat test for whether a common base string exists.