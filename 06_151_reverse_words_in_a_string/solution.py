class Solution(object):
    def reverseWords(self, s):
        return ' '.join(reversed(s.split()))


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ("the sky is blue", "blue is sky the"),
        ("  hello world  ", "world hello"),
        ("a good   example", "example good a"),
    ]
    for s, expected in tests:
        result = sol.reverseWords(s)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status} | input: {s!r} | output: {result!r} | expected: {expected!r}")