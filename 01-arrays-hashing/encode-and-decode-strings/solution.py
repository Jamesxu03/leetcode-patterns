"""
Encode and Decode Strings | NeetCode 150 | Arrays & Hashing | Medium | LeetCode #271
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: write each string as "<length>#<string>". When decoding, read digits up to the
'#', which tells us exactly how many characters to take next, so the strings themselves
may contain '#', digits or anything else. (Premium on LeetCode; this is NeetCode's version.)
Time O(total characters) for both encode and decode, space O(total characters).
"""
from typing import List


class Solution:
    def encode(self, strs: List[str]) -> str:
        # Step 1: prefix every string with its length and a '#' separator
        parts = []
        for s in strs:
            parts.append(str(len(s)) + "#" + s)
        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            # Step 2: read the length: digits from i up to the next '#'
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            # Step 3: the string is the next `length` characters after the '#'
            start = j + 1
            result.append(s[start:start + length])
            # Step 4: jump past it to the next length prefix
            i = start + length
        return result


if __name__ == "__main__":
    sol = Solution()
    assert sol.encode(["hi", "there"]) == "2#hi5#there"
    assert sol.decode(sol.encode(["hi", "there"])) == ["hi", "there"]
    # strings containing '#' and digits, plus an empty string
    assert sol.decode(sol.encode(["a#b", "12#", ""])) == ["a#b", "12#", ""]
    assert sol.decode(sol.encode([])) == []                     # no strings at all
    assert sol.decode(sol.encode([""])) == [""]                 # a single empty string
    assert sol.decode(sol.encode(["x" * 12, "y"])) == ["x" * 12, "y"]  # two-digit length
    print("all tests passed")
