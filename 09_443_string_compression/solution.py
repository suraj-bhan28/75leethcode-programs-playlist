class Solution:
    def compress(self, chars: list[str]) -> int:
        size = len(chars)
        if size < 2:
            return 1
        i = j = 0
        while i < size:
            count = 1
            while i < size - 1 and chars[i] == chars[i + 1]:
                count += 1
                i += 1
            chars[j] = chars[i]
            j += 1
            if count > 1:
                for val in str(count):
                    chars[j] = val
                    j += 1
            i += 1
        return j


if __name__ == "__main__":
    sol = Solution()
    tests = [
        (["a", "a", "b", "b", "c", "c", "c"], 6, ["a", "2", "b", "2", "c", "3"]),
        (["a"], 1, ["a"]),
        (["a", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b"], 4, ["a", "b", "1", "2"]),
    ]
    for chars, expected_len, expected_chars in tests:
        original = chars.copy()  # the solution edits the list in place
        k = sol.compress(chars)
        ok = k == expected_len and chars[:k] == expected_chars
        status = "PASS" if ok else "FAIL"
        print(f"{status} | input: {original} | returned: {k} | chars[:k]: {chars[:k]} | expected: {expected_len}, {expected_chars}")