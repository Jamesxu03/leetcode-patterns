# Top K Frequent Elements

**NeetCode 150** · Arrays & Hashing · Medium · LeetCode #347

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a list of integers and a number `k`, return the `k` values that occur most often. The
answer is guaranteed to be unambiguous (no ties at the cut-off), and you may return the values
in any order.

```python
def topKFrequent(self, nums: List[int], k: int) -> List[int]
```

**Example:** `nums = [4, 7, 4, 1, 7, 4, 9]`, `k = 2` → `[4, 7]` (4 appears 3 times, 7 appears twice).

## Key idea

After counting, we need the values sorted by count, but a count can only be between 1 and n.
So instead of sorting (O(n log n)), use **bucket sort**: `buckets[f]` holds every value that
appears exactly `f` times. Reading the buckets from `n` down to 1 gives the most frequent first.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Count each value:** a dict `count` of value → frequency.
2. **Bucket by frequency:** a list of `n + 1` empty lists; put each value into `buckets[frequency]`.
3. **Collect from the top:** walk `f` from `n` down to 1, append values from `buckets[f]`, and
   stop as soon as the result has `k` values.

## Visual

```mermaid
flowchart TD
    A["Count each value in nums"] --> B["Make n + 1 empty buckets"]
    B --> C["Put each value into bucket at its count"]
    C --> D["f = n"]
    D --> E["Append every value in bucket f to result"]
    E --> F{"result has k values?"}
    F -->|"yes"| G["Return result"]
    F -->|"no"| H["f = f - 1"]
    H --> E
```

Trace for `nums = [4, 7, 4, 1, 7, 4, 9]`, `k = 2` (n = 7):

| Step | f | `buckets[f]` | result after |
|---|---|---|---|
| count | | | `{4: 3, 7: 2, 1: 1, 9: 1}` |
| 1 | 7 | `[]` | `[]` |
| 2 | 6 | `[]` | `[]` |
| 3 | 5 | `[]` | `[]` |
| 4 | 4 | `[]` | `[]` |
| 5 | 3 | `[4]` | `[4]` |
| 6 | 2 | `[7]` | `[4, 7]` → k reached, return |

```
frequency:  0    1      2    3    4    5    6    7
buckets:   [ ]  [1,9]  [7]  [4]  [ ]  [ ]  [ ]  [ ]
                                      ←── read from the right
```

## Complexity

- **Time:** O(n). Counting is one pass, bucketing is one pass over distinct values, and the
  bucket walk touches n + 1 buckets.
- **Space:** O(n) for the counter and the buckets.

Sorting the counted values by frequency is O(n log n); a size-k heap is O(n log k).

## Common mistakes

- Making only `n` buckets: a value that fills the whole list has frequency `n`, so you need `n + 1`.
- Indexing buckets by value instead of by frequency.
- Not stopping at `k`, which returns extra values when a bucket has more than one value.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [top-k-frequent-elements](https://leetcode.com/problems/top-k-frequent-elements/)
