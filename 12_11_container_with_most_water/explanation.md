# 11. Container With Most Water (Medium)

🔗 [LeetCode Link](https://leetcode.com/problems/container-with-most-water/)

## 1. Problem Description

I am given an integer array `height` of length `n`. There are `n` vertical lines, where line `i` goes from `(i, 0)` to `(i, height[i])`. I have to pick two lines that, together with the x-axis, form a container holding the **most water**, and return that maximum amount. I cannot tilt the container.

- `[1,8,6,2,5,4,8,3,7]` → `49`
- `[1,1]` → `1`

Constraints: `n == height.length`, `2 <= n <= 10^5`, `0 <= height[i] <= 10^4`.

## 2. How I Thought About It

- The water held between two lines is `width × min(height of the two lines)`. The shorter line decides the water level.
- Checking every pair would be `O(n²)`, too slow for `n = 10^5`.
- I started with the **widest** container, using one pointer at each end. Then I move the pointers inward.
- The width always shrinks when I move a pointer, so the only way to get a bigger area is to find a **taller** line.
- The shorter line is the bottleneck. If I moved the taller line, the height could not improve (it is still limited by the shorter one) and the width would shrink, so the area could only get worse. So I move the **shorter** line inward and hope for a taller one.
- I update `max_area` at every step and return it at the end.

## 3. My Solution

```python
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        max_area = 0

        while left < right:
            h = min(height[left], height[right])
            w = right - left
            max_area = max(max_area, h * w)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_area
```

## 4. Breakdown of My Code

| Line | What I did |
|------|------------|
| `left, right = 0, len(height) - 1` | I started with the two outermost lines, which give the maximum width. |
| `max_area = 0` | The best area found so far. |
| `while left < right` | I continue until the pointers meet, since a container needs two different lines. |
| `h = min(height[left], height[right])` | The water level is limited by the shorter line. |
| `w = right - left` | The distance between the two lines is the width. |
| `max_area = max(max_area, h * w)` | I kept the larger of the old best and the current area. |
| `if height[left] < height[right]: left += 1` | The left line is shorter, so I moved it inward to look for a taller one. |
| `else: right -= 1` | Otherwise the right line is shorter (or equal), so I moved it inward. |
| `return max_area` | I returned the best area. |

When the two heights are equal, moving either pointer is fine, because neither line can be part of a better container with the other one still in place.

**Dry run:** `height = [1,8,6,2,5,4,8,3,7]`
- `left=0 (1), right=8 (7)`: h=1, w=8, area=8, max=8. Left is shorter, `left=1`
- `left=1 (8), right=8 (7)`: h=7, w=7, area=49, max=49. Right is shorter, `right=7`
- `left=1 (8), right=7 (3)`: h=3, w=6, area=18. Right is shorter, `right=6`
- `left=1 (8), right=6 (8)`: h=8, w=5, area=40. Equal, `right=5`
- `left=1 (8), right=5 (4)`: h=4, w=4, area=16. `right=4`
- `left=1 (8), right=4 (5)`: h=5, w=3, area=15. `right=3`
- `left=1 (8), right=3 (2)`: h=2, w=2, area=4. `right=2`
- `left=1 (8), right=2 (6)`: h=6, w=1, area=6. `right=1`
- Pointers meet, so the loop ends. Result: `49`

**Dry run 2:** `height = [1,1]`
- `left=0, right=1`: h=1, w=1, area=1. Return `1`

## 5. Complexity

- **Time:** `O(n)`. Each pointer moves inward at most `n` times in total.
- **Space:** `O(1)`. Only a few variables.

## 6. Other Methods I Can Try

**Method 2: Brute force (too slow)**
```python
class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        best = 0
        for i in range(n):
            for j in range(i + 1, n):
                best = max(best, min(height[i], height[j]) * (j - i))
        return best
```
Time `O(n²)`. It is correct, but it times out on large input.

**Method 3: Two pointers with skipping**
```python
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        best = 0
        while left < right:
            h = min(height[left], height[right])
            best = max(best, h * (right - left))
            while left < right and height[left] <= h:
                left += 1
            while left < right and height[right] <= h:
                right -= 1
        return best
```
After computing an area, I skip every line that is not taller than the current water level, because none of them can give a better area with a smaller width.

**Method 4: Sort by height and track positions**

Process the lines from tallest to shortest. For each line as the shorter side, the best partner is the farthest tallest line already seen. Keep the smallest and largest index seen so far. Time `O(n log n)`. It is more complicated than two pointers, but it shows a different way to think about the problem.

## 7. What I Learned
- The area depends on the **shorter** line, so I always move the shorter pointer.
- Starting with the maximum width means I only need to look for taller lines as the width shrinks.
- A greedy pointer move can be proved safe: moving the taller line can never improve the answer.