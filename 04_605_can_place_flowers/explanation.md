# 605. Can Place Flowers (Easy)

🔗 [LeetCode Link](https://leetcode.com/problems/can-place-flowers/)

## 1. Problem Description

I am given a `flowerbed` array where `0` means an empty plot and `1` means a plot with a flower. Flowers cannot be planted in **adjacent** plots. I am also given an integer `n`, and I have to return `True` if I can plant `n` new flowers without breaking that rule, otherwise `False`.

- `[1,0,0,0,1]`, `n = 1` → `true`
- `[1,0,0,0,1]`, `n = 2` → `false`
- `[0,0,1,0,0]`, `n = 1` → `true`

Constraints: `1 <= flowerbed.length <= 2 * 10^4`, each value is `0` or `1`, there are no two adjacent flowers in the input, and `0 <= n <= flowerbed.length`.

## 2. How I Thought About It

- A flower can go into plot `i` only if plot `i` is empty **and** both neighbours are empty.
- The first and last plots have only one neighbour. For those, the missing neighbour counts as empty, so I wrote `(i == 0) or ...` and `(i == length - 1) or ...`.
- I go from left to right and plant a flower **as soon as** it is possible. This greedy choice is safe: planting as early as I can never blocks more spots than planting later would.
- After planting, I change `flowerbed[i]` to `1`. This is important, because the next plot must now see this new flower as its left neighbour.
- I count `n` down and return `True` the moment it reaches `0`, so I stop early.
- If `n == 0` at the start, nothing needs planting, so I return `True` immediately.

## 3. My Solution

```python
class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if n == 0:
            return True

        length = len(flowerbed)
        for i in range(length):
            if flowerbed[i] == 0:
                empty_left = (i == 0) or (flowerbed[i - 1] == 0)
                empty_right = (i == length - 1) or (flowerbed[i + 1] == 0)

                if empty_left and empty_right:
                    flowerbed[i] = 1
                    n -= 1
                    if n == 0:
                        return True

        return False
```

## 4. Breakdown of My Code

| Line | What I did |
|------|------------|
| `if n == 0: return True` | If I need to plant no flowers, the answer is already `True`. |
| `length = len(flowerbed)` | I stored the length once. |
| `for i in range(length)` | I visited every plot from left to right. |
| `if flowerbed[i] == 0` | I only consider plots that are empty. |
| `empty_left = (i == 0) or (flowerbed[i - 1] == 0)` | The left side is free if I am at the first plot (no neighbour) or the left plot is empty. |
| `empty_right = (i == length - 1) or (flowerbed[i + 1] == 0)` | The right side is free if I am at the last plot or the right plot is empty. |
| `if empty_left and empty_right` | Both sides are free, so I can plant here. |
| `flowerbed[i] = 1` | I planted the flower so later plots see it. |
| `n -= 1` | One less flower left to plant. |
| `if n == 0: return True` | I planted all I needed, so I stopped early. |
| `return False` | I reached the end and still had flowers left to plant. |

Python's `or` stops early, so when `i == 0` it never evaluates `flowerbed[i - 1]`. That is what protects me from an index error at the edges.

**Dry run 1:** `flowerbed = [1,0,0,0,1]`, `n = 1`
- `i=0`: value is 1, skip
- `i=1`: value 0, left is 1 → `empty_left = False`, skip
- `i=2`: value 0, left is 0, right is 0 → both free, plant. `flowerbed = [1,0,1,0,1]`, `n = 0` → return `True`

**Dry run 2:** `flowerbed = [1,0,0,0,1]`, `n = 2`
- `i=2`: plant, `flowerbed = [1,0,1,0,1]`, `n = 1`
- `i=3`: value 0, left is 1 → not free, skip
- `i=4`: value 1, skip
- Loop ends with `n = 1` → return `False`

**Dry run 3 (edge):** `flowerbed = [0,0,1,0,0]`, `n = 1`
- `i=0`: value 0, `i == 0` so left is free, right is 0 → plant. `n = 0` → return `True`

## 5. Complexity

- **Time:** `O(n)`. I visit each plot at most once.
- **Space:** `O(1)` extra.
- **Side effect:** my solution **modifies the input list**. That is fine on LeetCode, but in real code I might not want to change the caller's data.

## 6. Other Methods I Can Try

**Method 2: Without modifying the input (skip ahead after planting)**
```python
class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        i = 0
        length = len(flowerbed)
        while i < length:
            if flowerbed[i] == 0 and (i == 0 or flowerbed[i - 1] == 0) and (i == length - 1 or flowerbed[i + 1] == 0):
                n -= 1
                i += 2   # next plot is blocked, so jump over it
            else:
                i += 1
        return n <= 0
```

**Method 3: Pad the array with zeros**
```python
class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        bed = [0] + flowerbed + [0]
        for i in range(1, len(bed) - 1):
            if bed[i - 1] == 0 and bed[i] == 0 and bed[i + 1] == 0:
                bed[i] = 1
                n -= 1
        return n <= 0
```
Adding a fake empty plot at each end removes the need for the edge checks. It uses `O(n)` extra space.

**Method 4: Count runs of zeros (math)**

For a run of `k` consecutive zeros between two flowers, I can plant `(k - 1) // 2` flowers. At the left or right edge of the bed, the run gets an extra virtual zero, so the formula becomes `(k + 1) // 2` for edge runs (or `(k + 2) // 2` when the whole bed is zeros). This is faster to reason about once I understand the pattern, but easier to get wrong.

## 7. What I Learned
- A greedy choice (plant as early as possible) works here because it never hurts later plots.
- Edge plots need special handling, and `or` short-circuiting avoids index errors.
- Updating the array after planting is what keeps the next check correct.
- Padding the array with zeros is a neat trick to avoid edge cases.