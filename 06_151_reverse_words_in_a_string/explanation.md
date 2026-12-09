# 151. Reverse Words in a String (Medium)

🔗 [LeetCode Link](https://leetcode.com/problems/reverse-words-in-a-string/)

## 1. Problem Description

I am given a string `s`. I have to reverse the **order of the words** and return the result. A word is a sequence of non-space characters. The input may have leading spaces, trailing spaces, or multiple spaces between words, but the output must have words separated by a **single space** and no extra spaces at the start or end.

- `"the sky is blue"` → `"blue is sky the"`
- `"  hello world  "` → `"world hello"`
- `"a good   example"` → `"example good a"`

Constraints: `1 <= s.length <= 10^4`, `s` contains English letters, digits and spaces, and there is at least one word in `s`.

## 2. How I Thought About It

- The hard part of this problem is the messy spaces. Python's `split()` with **no argument** solves it: it splits on any amount of whitespace and ignores leading and trailing spaces, so I get a clean list of words.
- Once I have the list of words, I only need to reverse their order. `reversed()` does that.
- Finally, `' '.join(...)` puts the words back together with exactly one space between them.
- So the whole problem becomes three steps: **split, reverse, join**.

## 3. My Solution

```python
class Solution(object):
    def reverseWords(self, s):
        return ' '.join(reversed(s.split()))
```

## 4. Breakdown of My Code

| Part | What I did |
|------|------------|
| `s.split()` | I split the string into a list of words. With no argument, it handles multiple spaces and ignores spaces at both ends. |
| `reversed(...)` | I reversed the order of the words. It returns an iterator, not a list. |
| `' '.join(...)` | I joined the words with a single space between each pair. |
| `return` | I returned the final string. |

**Dry run 1:** `s = "the sky is blue"`
- `split()` → `["the", "sky", "is", "blue"]`
- `reversed` → `blue, is, sky, the`
- `join` → `"blue is sky the"`

**Dry run 2:** `s = "  hello world  "`
- `split()` → `["hello", "world"]` (extra spaces are gone)
- `reversed` → `world, hello`
- `join` → `"world hello"`

**Dry run 3:** `s = "a good   example"`
- `split()` → `["a", "good", "example"]`
- `reversed` → `example, good, a`
- `join` → `"example good a"`

## 5. Complexity

- **Time:** `O(n)`. `split`, `reversed` and `join` each go over the data once.
- **Space:** `O(n)` for the list of words and the output string.

## 6. Other Methods I Can Try

**Method 2: Slicing instead of `reversed`**
```python
class Solution:
    def reverseWords(self, s: str) -> str:
        return ' '.join(s.split()[::-1])
```
`[::-1]` reverses the list by slicing. It is very common in Python.

**Method 3: Two pointers on the list of words**
```python
class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split()
        i, j = 0, len(words) - 1
        while i < j:
            words[i], words[j] = words[j], words[i]
            i += 1
            j -= 1
        return ' '.join(words)
```
This swaps the first and last words, then moves inward, without using `reversed()`.

**Method 4: Manual scan from the end (no `split`)**
```python
class Solution:
    def reverseWords(self, s: str) -> str:
        result = []
        i = len(s) - 1
        while i >= 0:
            if s[i] == ' ':
                i -= 1
                continue
            j = i
            while i >= 0 and s[i] != ' ':
                i -= 1
            result.append(s[i + 1:j + 1])
        return ' '.join(result)
```
I walk from the right, skip spaces, find where each word starts and ends, and add the words in the order I meet them, which is already reversed. This is the version an interviewer may ask for when built-in `split` is not allowed.

**Method 5: Using a stack**
```python
class Solution:
    def reverseWords(self, s: str) -> str:
        stack = s.split()
        result = []
        while stack:
            result.append(stack.pop())
        return ' '.join(result)
```
The last word pushed is the first one popped, which gives the reverse order.

**Follow-up (in-place for mutable strings):** In languages where strings can be changed, the usual trick is to reverse the whole string first, then reverse each word individually. Python strings are immutable, so this needs a list of characters.

## 7. What I Learned
- `split()` with no argument handles leading, trailing and repeated spaces automatically.
- `reversed()` returns an iterator and `[::-1]` returns a new list, and both work with `join`.
- A problem can look hard because of edge cases, and the right built-in can remove all of them.
- I should also know the manual version, because interviews may not allow `split`.