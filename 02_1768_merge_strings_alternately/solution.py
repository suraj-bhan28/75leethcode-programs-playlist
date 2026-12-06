class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i = 0
        j = 0
        result = []
        while i < len(word1) and j < len(word2):
            result.append(word1[i])
            i += 1
            result.append(word2[j])
            j += 1
        result.append(word1[i:])
        result.append(word2[j:])
        return "".join(result)


if __name__ == "__main__":
    s = Solution()
    tests = [
        ("abc", "pqr", "apbqcr"),
        ("ab", "pqrs", "apbqrs"),
        ("abcd", "pq", "apbqcd"),
    ]
    for word1, word2, expected in tests:
        result = s.mergeAlternately(word1, word2)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status} | input: {word1!r}, {word2!r} | output: {result!r} | expected: {expected!r}")