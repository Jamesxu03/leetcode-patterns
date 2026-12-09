# Group Anagrams

**NeetCode 150** · Arrays & Hashing · Medium · LeetCode #49

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a list of lowercase words. Put the words into buckets so that two words share a bucket
exactly when one is a rearrangement of the other's letters. Return the list of buckets; the order
of buckets and of words inside a bucket doesn't matter.

```python
def groupAnagrams(self, strs: List[str]) -> List[List[str]]
```

**Example:** `["pots", "stop", "cat", "tops", "act", "dog"]` →
`[["pots", "stop", "tops"], ["cat", "act"], ["dog"]]`.

## Key idea

Give every word a **signature** that is identical for all its anagrams: the count of each of
the 26 letters, as a tuple. Use that tuple as a dictionary key and append the word to its list.
Comparing every pair of words with an anagram check would be O(m²·n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Signature map:** `groups = defaultdict(list)` from signature → words.
2. **Build the signature:** for each word, a list of 26 zeros, `+1` at `ord(ch) - ord("a")` per letter.
3. **File the word:** `groups[tuple(count)].append(word)` (lists can't be dict keys, tuples can).
4. **Return the buckets:** `list(groups.values())`.

## Visual

```mermaid
flowchart LR
    W1["pots"] --> K1("signature: o1 p1 s1 t1")
    W2["stop"] --> K1
    W3["tops"] --> K1
    W4["cat"] --> K2("signature: a1 c1 t1")
    W5["act"] --> K2
    W6["dog"] --> K3("signature: d1 g1 o1")
    K1 --> G1["group: pots, stop, tops"]
    K2 --> G2["group: cat, act"]
    K3 --> G3["group: dog"]
```

Trace for `["pots", "stop", "cat", "tops", "act", "dog"]` (signature written as the non-zero letters):

| Step | word | signature | `groups` after |
|---|---|---|---|
| 1 | pots | o1 p1 s1 t1 | `{opst: [pots]}` |
| 2 | stop | o1 p1 s1 t1 | `{opst: [pots, stop]}` |
| 3 | cat | a1 c1 t1 | `{opst: [...], act: [cat]}` |
| 4 | tops | o1 p1 s1 t1 | `{opst: [pots, stop, tops], act: [cat]}` |
| 5 | act | a1 c1 t1 | `{..., act: [cat, act]}` |
| 6 | dog | d1 g1 o1 | `{..., dgo: [dog]}` |

```
"cat" →  a b c d ... t ... z
         1 0 1 0 ... 1 ... 0   ← this 26-tuple is the dictionary key
```

## Complexity

- **Time:** O(m · n) for m words of average length n: each letter is counted once, and building
  a 26-tuple is constant work.
- **Space:** O(m · n) to store all the words in the map.

Using `"".join(sorted(word))` as the key is simpler to write but O(m · n log n). Brute-force
pairwise comparison is O(m² · n).

## Common mistakes

- Using the count **list** as a key: lists aren't hashable, so convert to a `tuple`.
- Using `set(word)` as the key: `"aab"` and `"abb"` would wrongly land together.
- Forgetting the empty string: it's a valid word and forms its own group.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [group-anagrams](https://leetcode.com/problems/group-anagrams/)
