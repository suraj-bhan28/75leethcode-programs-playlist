# 345. Reverse Vowels of a String (Easy)

🔗 [LeetCode Link](https://leetcode.com/problems/reverse-vowels-of-a-string/)

## 1. Problem Description

I am given a string `s`. I have to reverse **only the vowels** in it and return the new string. The vowels are `a`, `e`, `i`, `o`, `u`, in both lowercase and uppercase. Every other character stays in its place.

- `"IceCreAm"` → `"AceCreIm"`
- `"leetcode"` → `"leotcede"`
- `"hello"` → `"holle"`

Constraints: `1 <= s.length <= 3 * 10^5`, `s` has printable ASCII characters.

## 2. How I Thought About It

- Strings in Python are immutable, so I first converted `s` into a list so that I can swap characters.
- I need the first vowel to swap with the last vowel, the second with the second last, and so on. This is a classic **two pointer** pattern: `i` from the left, `j` from the right.
- `i` moves right until it lands on a vowel. `j` moves left until it lands on a vowel. Then I swap and move both inward.
- Inside the inner loops I kept the condition `i < j` so the pointers never cross each other while skipping consonants.
- I stored the vowels in one string `'aeiouAEIOU'` so that uppercase vowels are also handled.

## 3. My Solution

```python
class Solution:
    def reverseVowels(self, s: str) -> str:
        vowel = 'aeiouAEIOU'
        s = list(s)
        n = len(s)
        i = 0
        j = n - 1
        while i < j:
            while i < j and s[i] not in vowel:
                i += 1
            while i < j and s[j] not in vowel:
                j -= 1
            s[i], s[j] = s[j], s[i]
            i += 1
            j -= 1
        s = ''.join(s)
        return s
```

## 4. Breakdown of My Code

| Line | What I did |
|------|------------|
| `vowel = 'aeiouAEIOU'` | I listed all vowels, both cases, to check against. |
| `s = list(s)` | I converted the string to a list because strings cannot be changed in place. |
| `i = 0`, `j = n - 1` | I put one pointer at the start and one at the end. |
| `while i < j` | I keep going until the pointers meet. |
| `while i < j and s[i] not in vowel: i += 1` | I moved the left pointer forward past consonants. |
| `while i < j and s[j] not in vowel: j -= 1` | I moved the right pointer backward past consonants. |
| `s[i], s[j] = s[j], s[i]` | I swapped the two vowels. |
| `i += 1`, `j -= 1` | I moved both pointers inward for the next pair. |
| `''.join(s)` | I joined the list back into a string and returned it. |

If `i == j` after the skipping, the swap just swaps a character with itself, which does nothing, so it is safe.

**Dry run 1:** `s = "hello"`
- `i=0, j=4`: `h` is not a vowel, so `i=1`. `o` is a vowel, so `j` stays 4.
- Swap `e` and `o` → `"holle"`, then `i=2, j=3`.
- `s[2] = 'l'` is not a vowel, so `i=3`. Now `i == j`, so the inner loop stops.
- Swap `s[3]` with itself, then `i=4, j=2`. The loop ends.
- Result: `"holle"`

**Dry run 2:** `s = "IceCreAm"`
- `i=0`: `I` is a vowel. `j=7`: `m` is not, so `j=6`: `A` is a vowel.
- Swap `I` and `A` → `"AceCreIm"`, then `i=1, j=5`.
- `i=1`: `c` no, `i=2`: `e` yes. `j=5`: `e` yes.
- Swap `e` and `e` (same letter), then `i=3, j=4`.
- `s[3] = 'C'` is not a vowel, so `i=4`. Now `i == j`, so the loop stops.
- Result: `"AceCreIm"`

## 5. Complexity

- **Time:** `O(n)`. Each pointer moves across the string at most once.
- **Space:** `O(n)` for the list copy of the string.

## 6. Other Methods I Can Try

**Method 1: Use a `set` for vowels (faster lookup)**
```python
class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set('aeiouAEIOU')
        s = list(s)
        i, j = 0, len(s) - 1
        while i < j:
            while i < j and s[i] not in vowels:
                i += 1
            while i < j and s[j] not in vowels:
                j -= 1
            s[i], s[j] = s[j], s[i]
            i += 1
            j -= 1
        return ''.join(s)
```
A `set` lookup is `O(1)`, while a string lookup scans up to 10 characters. The difference is small here, but it is a good habit.

**Method 2: Collect vowels, then refill in reverse order**
```python
class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set('aeiouAEIOU')
        found = [c for c in s if c in vowels]
        result = []
        for c in s:
            if c in vowels:
                result.append(found.pop())
            else:
                result.append(c)
        return ''.join(result)
```
I first collect all vowels in order. Then, going through the string again, every time I meet a vowel I put in the **last** unused one with `pop()`. This uses two passes and `O(n)` extra space, but it is easy to read.

**Method 3: Two pointers with an `if/else` (one loop)**
```python
class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set('aeiouAEIOU')
        s = list(s)
        i, j = 0, len(s) - 1
        while i < j:
            if s[i] not in vowels:
                i += 1
            elif s[j] not in vowels:
                j -= 1
            else:
                s[i], s[j] = s[j], s[i]
                i += 1
                j -= 1
        return ''.join(s)
```
This removes the nested loops. Each step moves one pointer or swaps, so the logic is simpler to follow.

## 7. What I Learned
- Python strings are immutable, so I convert to a list when I need to swap characters.
- Two pointers from both ends are the natural fit when I need to pair the first with the last.
- Keeping `i < j` inside the inner `while` loops prevents the pointers from crossing.
- A `set` is a faster way to check membership than a string.