class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_candies = max(candies)
        result = []

        for candy in candies:
            result.append(candy + extraCandies >= max_candies)

        return result


if __name__ == "__main__":
    s = Solution()
    tests = [
        ([2, 3, 5, 1, 3], 3, [True, True, True, False, True]),
        ([4, 2, 1, 1, 2], 1, [True, False, False, False, False]),
        ([12, 1, 12], 10, [True, False, True]),
    ]
    for candies, extra, expected in tests:
        result = s.kidsWithCandies(candies, extra)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status} | input: {candies}, {extra} | output: {result} | expected: {expected}")