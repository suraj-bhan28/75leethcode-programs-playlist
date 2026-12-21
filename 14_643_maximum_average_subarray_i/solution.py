class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        window_sum = sum(nums[:k])
        max_sum = window_sum

        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]
            max_sum = max(max_sum, window_sum)
        return max_sum / k


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ([1, 12, -5, -6, 50, 3], 4, 12.75),
        ([5], 1, 5.0),
    ]
    for nums, k, expected in tests:
        result = sol.findMaxAverage(nums, k)
        status = "PASS" if abs(result - expected) < 1e-5 else "FAIL"
        print(f"{status} | input: {nums}, k={k} | output: {result} | expected: {expected}")