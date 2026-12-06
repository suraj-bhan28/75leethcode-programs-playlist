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


if __name__ == "__main__":
    s = Solution()
    tests = [
        ([1, 0, 0, 0, 1], 1, True),
        ([1, 0, 0, 0, 1], 2, False),
        ([0, 0, 1, 0, 0], 1, True),
    ]
    for flowerbed, n, expected in tests:
        original = flowerbed.copy()   # the solution edits the list, so keep a copy to print
        result = s.canPlaceFlowers(flowerbed, n)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status} | input: {original}, {n} | output: {result} | expected: {expected}")