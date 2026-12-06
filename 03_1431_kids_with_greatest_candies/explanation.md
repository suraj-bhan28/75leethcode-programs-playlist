# 1431. Kids With the Greatest Number of Candies (Easy)

🔗 [LeetCode Link](https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/)

## 1. Problem Description

I am given an array `candies`, where `candies[i]` is the number of candies the i-th kid has, and an integer `extraCandies`. For each kid, I have to check whether giving them **all** the extra candies would make them have the greatest number of candies (a tie with the maximum also counts). I return a boolean array.

- `[2,3,5,1,3]`, `3` → `[true,true,true,false,true]`
- `[4,2,1,1,2]`, `1` → `[true,false,false,false,false]`
- `[12,1,12]`, `10` → `[true,false,true]`

## 2. How I Thought About It

- My first thought was to give extra candies to each kid and compare with every other kid. That would be slow, since it means a nested loop.
- Then I realised I only need to compare each kid with **one number**: the current maximum. If a kid plus the extra candies reaches that maximum, they can be the greatest.
- So I find the maximum once, then check each kid against it.
- I used `>=` and not `>` because the problem says a tie with the maximum still counts.

## 3. My Solution

```python
class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_candies = max(candies)
        result = []

        for candy in candies:
            result.append(candy + extraCandies >= max_candies)

        return result
```

## 4. Breakdown of My Code

| Line | What I did |
|------|------------|
| `max_candies = max(candies)` | I found the highest candy count once, before the loop. |
| `result = []` | I made an empty list to store one `True`/`False` per kid, in the same order. |
| `for candy in candies` | I went through each kid's candy count. |
| `candy + extraCandies >= max_candies` | I gave this kid all the extra candies and checked whether they now reach the maximum. This comparison is already `True` or `False`, so I did not need an `if/else`. |
| `result.append(...)` | I saved that answer in the list. |
| `return result` | I returned the finished list. |

**Dry run:** `candies = [2, 3, 5, 1, 3]`, `extraCandies = 3`
- `max_candies = 5`
- 2+3=5 ≥ 5 → `True`
- 3+3=6 ≥ 5 → `True`
- 5+3=8 ≥ 5 → `True`
- 1+3=4 ≥ 5 → `False`
- 3+3=6 ≥ 5 → `True`
- Result: `[True, True, True, False, True]`

## 5. Complexity

- **Time:** `O(n)`. I do one pass for `max()` and one pass for the loop.
- **Space:** `O(1)` extra, not counting the output list.
- **Mistake to avoid:** if I had called `max(candies)` inside the loop, it would have become `O(n²)`.

## 6. Other Methods I Can Try

**Method 2: List comprehension**
```python
class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_candies = max(candies)
        return [c + extraCandies >= max_candies for c in candies]
```

**Method 3: Compare with `max - extraCandies`**
```python
class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        threshold = max(candies) - extraCandies
        return [c >= threshold for c in candies]
```

**Method 4: `map` and `lambda`**
```python
class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_candies = max(candies)
        return list(map(lambda c: c + extraCandies >= max_candies, candies))
```

**Method 5: Find the max manually (no `max()`)**
```python
class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_candies = candies[0]
        for c in candies:
            if c > max_candies:
                max_candies = c
        return [c + extraCandies >= max_candies for c in candies]
```

## 7. What I Learned
- Find a value that never changes (like the max) once, outside the loop.
- A comparison already gives a boolean, so I can append it directly.