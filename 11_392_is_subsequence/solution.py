class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i, j = 0, 0
        while i < len(s) and j < len(t):
            if s[i] == t[j]:
                i += 1
            j += 1
        return i == len(s)


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ("abc", "ahbgdc", True),
        ("axc", "ahbgdc", False),
        ("", "ahbgdc", True),
    ]
    for s, t, expected in tests:
        result = sol.isSubsequence(s, t)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status} | input: {s!r}, {t!r} | output: {result} | expected: {expected}")