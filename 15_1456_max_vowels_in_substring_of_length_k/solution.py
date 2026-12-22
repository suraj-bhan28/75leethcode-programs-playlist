class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = {'a', 'e', 'i', 'o', 'u'}
        current_vowels = 0
        for i in range(k):
            if s[i] in vowels:
                current_vowels += 1
        max_vowels = current_vowels
        for right in range(k, len(s)):
            if s[right] in vowels:
                current_vowels += 1
            if s[right - k] in vowels:
                current_vowels -= 1

            max_vowels = max(max_vowels, current_vowels)
            if max_vowels == k:
                return k
        return max_vowels


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ("abciiidef", 3, 3),
        ("aeiou", 2, 2),
        ("leetcode", 3, 2),
    ]
    for s, k, expected in tests:
        result = sol.maxVowels(s, k)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status} | input: {s!r}, k={k} | output: {result} | expected: {expected}")