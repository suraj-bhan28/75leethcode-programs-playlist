class Solution:
    def reverseVowels(self, s: str) -> str:
        vowel = 'aeiouAEIOU'
        s = list(s)
        n = len(s)
        i = 0
        j = n - 1
        while i < j:
            while i < j and s[i] not in vowel:
                i += 1
            while i < j and s[j] not in vowel:
                j -= 1
            s[i], s[j] = s[j], s[i]
            i += 1
            j -= 1
        s = ''.join(s)
        return s


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ("IceCreAm", "AceCreIm"),
        ("leetcode", "leotcede"),
        ("hello", "holle"),
    ]
    for s, expected in tests:
        result = sol.reverseVowels(s)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status} | input: {s!r} | output: {result!r} | expected: {expected!r}")