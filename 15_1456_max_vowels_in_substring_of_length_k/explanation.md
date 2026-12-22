# 1456. Maximum Number of Vowels in a Substring of Given Length (Medium)

🔗 [LeetCode Link](https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/)

## 1. Problem Description

I am given a string `s` and an integer `k`. I have to return the **maximum number of vowel letters** (`a, e, i, o, u`) in any substring of `s` with length `k`.

- `s = "abciiidef"`, `k = 3` → `3` (substring `"iii"`)
- `s = "aeiou"`, `k = 2` → `2`
- `s = "leetcode"`, `k = 3` → `2` (substring `"lee"`, `"eet"` or `"ode"`)

Constraints: `1 <= s.length <= 10^5`, `s` has lowercase English letters, `1 <= k <= s.length`.

## 2. How I Thought About It

- The window size is fixed at `k`, so this is a **sliding window** problem.
- Counting vowels again for every window would cost `O(n × k)`.
- Instead I count the vowels of the first `k` characters once. Then, as the window moves one step to the right, I add 1 if the new character is a vowel and subtract 1 if the character that left is a vowel.
- I stored the vowels in a `set` so each check is `O(1)`.
- A window of length `k` can hold at most `k` vowels. So if `max_vowels` reaches `k`, no window can do better and I return early.

## 3. My Solution

```python
class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = {'a', 'e', 'i', 'o', 'u'}
        current_vowels = 0
        for i in range(k):
            if s[i] in vowels:
                current_vowels += 1
        max_vowels = current_vowels
        for right in range(k, len(s)):
            if s[right] in vowels:
                current_vowels += 1
            if s[right - k] in vowels:
                current_vowels -= 1

            max_vowels = max(max_vowels, current_vowels)
            if max_vowels == k:
                return k
        return max_vowels
```

## 4. Breakdown of My Code

| Line | What I did |
|------|------------|
| `vowels = {...}` | A set of vowels for fast lookup. |
| `for i in range(k)` | I counted the vowels in the first window. |
| `max_vowels = current_vowels` | The first window is the best so far. |
| `for right in range(k, len(s))` | `right` is the index of the new character entering the window. |
| `if s[right] in vowels: current_vowels += 1` | The new character is a vowel, so the count goes up. |
| `if s[right - k] in vowels: current_vowels -= 1` | The character that left the window was a vowel, so the count goes down. |
| `max_vowels = max(...)` | I kept the best count. |
| `if max_vowels == k: return k` | The best possible answer is `k`, so I stopped early. |
| `return max_vowels` | I returned the best count. |

**Dry run:** `s = "abciiidef"`, `k = 3`
- First window `"abc"`: vowels = 1 (`a`), `max = 1`
- `right=3` (`i`): add 1, remove `a` (`s[0]`) → 1, `max = 1`
- `right=4` (`i`): add 1, remove `b` → 2, `max = 2`
- `right=5` (`i`): add 1, remove `c` → 3, `max = 3`, which equals `k`, so return `3`

**Dry run 2:** `s = "leetcode"`, `k = 3`
- `"lee"`: 2 vowels, `max = 2`
- `"eet"`: add `t` (no), remove `l` (no) → wait, new char is `t`... the window is now `"eet"` with 2 vowels
- `"etc"`: 1, `"tco"`: 1, `"cod"`: 1, `"ode"`: 2
- Result: `2`

## 5. Complexity

- **Time:** `O(n)`. One pass for the first window and one for the rest.
- **Space:** `O(1)`. The vowel set has a fixed size of 5.

## 6. Other Methods I Can Try

**Method 2: Single loop**
```python
class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = set('aeiou')
        current = best = 0
        for i, ch in enumerate(s):
            if ch in vowels:
                current += 1
            if i >= k and s[i - k] in vowels:
                current -= 1
            best = max(best, current)
        return best
```
It builds and slides the window in one loop.

**Method 3: Prefix sums**
```python
class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = set('aeiou')
        prefix = [0]
        for ch in s:
            prefix.append(prefix[-1] + (ch in vowels))
        return max(prefix[i + k] - prefix[i] for i in range(len(s) - k + 1))
```
The vowels in any window equal `prefix[i + k] - prefix[i]`. It uses `O(n)` space.

**Method 4: Brute force**

Count the vowels in every window of length `k`. Time `O(n × k)`, too slow for large input.

## 7. What I Learned
- A fixed window size means a sliding window: add one on the right, remove one on the left.
- The answer can never exceed `k`, so I can stop early when I reach it.
- A `set` gives constant time membership checks.