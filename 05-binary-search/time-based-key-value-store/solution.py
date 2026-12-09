"""
Time Based Key Value Store | NeetCode 150 | Binary Search | Medium | LeetCode #981
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: for each key keep a list of (timestamp, value) pairs. Timestamps arrive in
increasing order, so the list is already sorted, and get() is a binary search
for the last timestamp that is <= the requested one.
Time O(1) per set, O(log n) per get; space O(total sets).
"""


class TimeMap:
    def __init__(self):
        # Step 1: key -> list of (timestamp, value), sorted by timestamp
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        # Step 2: timestamps only grow, so appending keeps the list sorted
        self.store.setdefault(key, []).append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        # Step 3: binary search for the last entry with time <= timestamp
        entries = self.store.get(key, [])
        res = ""
        l, r = 0, len(entries) - 1
        while l <= r:
            m = (l + r) // 2
            if entries[m][0] <= timestamp:
                res = entries[m][1]   # a valid candidate; a later one may also fit
                l = m + 1
            else:
                r = m - 1
        # Step 4: "" if every stored time is later than the request
        return res


if __name__ == "__main__":
    tm = TimeMap()
    tm.set("mood", "sleepy", 2)
    tm.set("mood", "happy", 5)
    tm.set("mood", "busy", 9)
    assert tm.get("mood", 7) == "happy"     # between two timestamps
    assert tm.get("mood", 5) == "happy"     # exact match
    assert tm.get("mood", 100) == "busy"    # after the last one
    assert tm.get("mood", 1) == ""          # before the first one
    assert tm.get("weather", 5) == ""       # unknown key
    tm.set("weather", "rain", 3)
    assert tm.get("weather", 3) == "rain"
    print("all tests passed")
