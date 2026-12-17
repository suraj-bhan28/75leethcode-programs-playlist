# 443. String Compression (Medium)

🔗 [LeetCode Link](https://leetcode.com/problems/string-compression/)

## 1. Problem Description

I am given an array of characters `chars`. I have to compress it **in place**: for each group of consecutive repeating characters, I write the character, and if the group length is more than 1, I also write the length as digits. The answer must be stored in `chars` itself, and I return the new length `k`. Only the first `k` characters of `chars` are checked. I must use only constant extra space.

- `["a","a","b","b","c","c","c"]` → returns `6`, `chars` starts with `["a","2","b","2","c","3"]`
- `["a"]` → returns `1`, `chars` starts with `["a"]`
- `["a","b","b","b","b","b","b","b","b","b","b","b","b"]` → returns `4`, `chars` starts with `["a","b","1","2"]`

Constraints: `1 <= chars.length <= 2000`, each element is a lowercase letter, uppercase letter, digit or symbol.

## 2. How I Thought About It

- Since I must change `chars` in place, I used **two pointers**: `i` reads the original characters, and `j` writes the compressed result. `j` never gets ahead of `i`, so I never overwrite something I still need.
- For each position, I count how many times the same character repeats by moving `i` forward while the next character is equal.
- Then I write the character at `j`. If the count is more than 1, I write the count digit by digit. I converted the count to a string (`str(count)`) because a count like `12` must be written as `'1'` and `'2'`.
- After a group is finished, I move `i` to the start of the next group.
- If the array has fewer than 2 characters, there is nothing to compress, so I return 1.

## 3. My Solution

```python
class Solution:
    def compress(self, chars: list[str]) -> int:
        size = len(chars)
        if size < 2:
            return 1
        i = j = 0
        while i < size:
            count = 1
            while i < size - 1 and chars[i] == chars[i + 1]:
                count += 1
                i += 1
            chars[j] = chars[i]
            j += 1
            if count > 1:
                for val in str(count):
                    chars[j] = val
                    j += 1
            i += 1
        return j
```

## 4. Breakdown of My Code

| Line | What I did |
|------|------------|
| `size = len(chars)` | I stored the length once. |
| `if size < 2: return 1` | A single character cannot be compressed, so the length stays 1. |
| `i = j = 0` | `i` is the read pointer and `j` is the write pointer. |
| `while i < size` | I process one group of equal characters per loop. |
| `count = 1` | The current character counts as one occurrence. |
| `while i < size - 1 and chars[i] == chars[i + 1]` | I looked ahead, and while the next character is the same I increased the count and moved `i`. |
| `chars[j] = chars[i]` | I wrote the group's character at the write position. |
| `j += 1` | I moved the write pointer. |
| `if count > 1: for val in str(count)` | If the group has repeats, I wrote each digit of the count. |
| `i += 1` | I moved to the first character of the next group. |
| `return j` | `j` is now the length of the compressed result. |

**Dry run 1:** `chars = ["a","a","b","b","c","c","c"]`
- Group `a`: count = 2, write `a` at 0, `2` at 1, `j = 2`
- Group `b`: count = 2, write `b` at 2, `2` at 3, `j = 4`
- Group `c`: count = 3, write `c` at 4, `3` at 5, `j = 6`
- Return `6`, and `chars` starts with `["a","2","b","2","c","3"]`

**Dry run 2:** `chars = ["a","b","b","b","b","b","b","b","b","b","b","b","b"]`
- Group `a`: count = 1, write `a`, `j = 1`
- Group `b`: count = 12, write `b`, then the digits `'1'` and `'2'`, `j = 4`
- Return `4`, and `chars` starts with `["a","b","1","2"]`

**Dry run 3:** `chars = ["a"]`
- `size < 2`, so return `1`.

## 5. Complexity

- **Time:** `O(n)`. `i` moves across the array once, and digit writing is tiny (at most 4 digits for counts up to 2000).
- **Space:** `O(1)` extra. I only used a few variables (`str(count)` is at most 4 characters).

## 6. Other Methods I Can Try

**Method 2: Group with a helper pointer**
```python
class Solution:
    def compress(self, chars: list[str]) -> int:
        write = 0
        read = 0
        while read < len(chars):
            start = read
            while read < len(chars) and chars[read] == chars[start]:
                read += 1
            chars[write] = chars[start]
            write += 1
            count = read - start
            if count > 1:
                for d in str(count):
                    chars[write] = d
                    write += 1
        return write
```
Instead of looking ahead, I remember where the group starts and measure its length at the end. This also removes the need for the `size < 2` check.

**Method 3: `itertools.groupby`**
```python
from itertools import groupby

class Solution:
    def compress(self, chars: list[str]) -> int:
        write = 0
        for ch, grp in groupby(chars):
            count = len(list(grp))
            chars[write] = ch
            write += 1
            if count > 1:
                for d in str(count):
                    chars[write] = d
                    write += 1
        return write
```
Short and readable. It is fine for LeetCode, but `list(grp)` makes a temporary list, so it is not strictly `O(1)` space.

**Method 4: Build a new string, then copy it back**
```python
class Solution:
    def compress(self, chars: list[str]) -> int:
        result = []
        i = 0
        while i < len(chars):
            j = i
            while j < len(chars) and chars[j] == chars[i]:
                j += 1
            result.append(chars[i])
            if j - i > 1:
                result.extend(str(j - i))
            i = j
        chars[:] = result
        return len(chars)
```
Easiest to understand, but it uses `O(n)` extra space, so it breaks the constant space requirement.

## 7. What I Learned
- In-place problems often need a **read pointer** and a **write pointer**.
- The write pointer never passes the read pointer, because compressed output is never longer than the input.
- A count above 9 must be split into digits, which `str(count)` makes easy.
- Looking ahead with `chars[i] == chars[i + 1]` needs the `i < size - 1` check to avoid an index error.