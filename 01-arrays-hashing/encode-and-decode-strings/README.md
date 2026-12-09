# Encode and Decode Strings

**NeetCode 150** · Arrays & Hashing · Medium · LeetCode #271

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Write two methods. `encode` squashes a list of strings into one single string; `decode` takes
that single string and rebuilds the exact original list. The strings can contain any characters
(including whatever separator you'd like to use), and can be empty. This one is premium on
LeetCode, so this follows NeetCode's version: a `Solution` class with `encode` and `decode`.

```python
def encode(self, strs: List[str]) -> str
def decode(self, s: str) -> List[str]
```

**Example:** `["a#b", "12#", ""]` → encoded `"3#a#b3#12#0#"` → decoded back to `["a#b", "12#", ""]`.

## Key idea

A plain separator (like a comma) breaks as soon as a string contains that separator. Instead,
put the **length first**: `len + "#" + string`. The decoder reads digits up to the first `#`,
then takes exactly that many characters, so it never has to look *inside* the string, and a `#`
in the content is harmless.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Prefix with length:** for each string `s`, emit `str(len(s)) + "#" + s`, then join everything.
2. **Read the length:** in `decode`, from position `i`, move `j` forward until `s[j] == "#"`;
   `int(s[i:j])` is the length.
3. **Take the string:** it's `s[j + 1 : j + 1 + length]`.
4. **Jump ahead:** set `i = j + 1 + length` and repeat until the end.

## Visual

```mermaid
flowchart TD
    A["i = 0, result is empty"] --> B{"i less than len of s?"}
    B -->|"no"| G["Return result"]
    B -->|"yes"| C["Move j from i to the next separator"]
    C --> D["length = number written between i and j"]
    D --> E["Append the next length characters after j"]
    E --> F["i = j + 1 + length"]
    F --> B
```

Trace decoding `"3#a#b3#12#0#"`:

| Step | i | j (the `#`) | length | string taken | next i |
|---|---|---|---|---|---|
| 1 | 0 | 1 | 3 | `"a#b"` | 5 |
| 2 | 5 | 6 | 3 | `"12#"` | 10 |
| 3 | 10 | 11 | 0 | `""` | 12 |
| end | 12 | | | | stop (12 = len) |

```
index:  0 1 2 3 4 5 6 7 8 9 10 11
char:   3 # a # b 3 # 1 2 #  0  #
        └len┘└str┘└len┘└str┘ └len┘ (empty string)
```

## Complexity

- **Time:** O(N) for both methods, where N is the total number of characters. Each character is
  read once.
- **Space:** O(N) for the encoded string and the decoded list.

A naive approach with a separator character is also O(N) but is simply wrong for some inputs;
escaping the separator works but is fiddlier.

## Common mistakes

- Reading only a single digit for the length: lengths of 10 or more need all digits up to `#`.
- Searching for the next `#` from the start of the string with `s.index("#")` instead of from `i`.
- Splitting on `#`: breaks as soon as a string contains `#`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [encode-and-decode-strings](https://leetcode.com/problems/encode-and-decode-strings/)
