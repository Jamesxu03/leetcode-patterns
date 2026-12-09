# Generate Parentheses

**NeetCode 150** · Backtracking · Medium · LeetCode #22

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a number `n`, produce every string made of `n` opening and `n` closing round brackets
that is properly balanced: reading left to right, you never close more than you've opened, and
everything opened is closed by the end.

```python
def generateParenthesis(self, n: int) -> List[str]
```

**Example:** `n = 2` → `["(())", "()()"]`.

## Key idea

Don't generate all 2²ⁿ bracket strings and filter them. Build the string left to right and only
make moves that can still lead to a valid answer: an `(` is allowed while `opened < n`, a `)` is
allowed only while `closed < opened`. With those two rules, every string that reaches length
2n is valid, so no work is wasted on dead strings.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Set up:** `res = []` and a `stack` of characters for the current path.
2. **Base case:** when `opened == closed == n`, join the stack and record it.
3. **Open:** if `opened < n`, push `(`, recurse with `opened + 1`, pop.
4. **Close:** if `closed < opened`, push `)`, recurse with `closed + 1`, pop.

## Visual

Every legal move for `n = 2` (node = string so far, with open/close counts):

```mermaid
flowchart TD
    A["empty, 0 open 0 closed"] -->|"open"| B["( : 1 open 0 closed"]
    B -->|"open"| C["(( : 2 open 0 closed"]
    B -->|"close"| D["() : 1 open 1 closed"]
    C -->|"close"| E["(() : 2 open 1 closed"]
    E -->|"close"| F["(()) record"]
    D -->|"open"| G["()( : 2 open 1 closed"]
    G -->|"close"| H["()() record"]
```

Trace (which moves are allowed at each node):

| Step | String | opened | closed | `(` allowed? (opened < 2) | `)` allowed? (closed < opened) |
|---|---|---|---|---|---|
| 1 | `""` | 0 | 0 | yes | no |
| 2 | `"("` | 1 | 0 | yes | yes |
| 3 | `"(("` | 2 | 0 | no | yes |
| 4 | `"(()"` | 2 | 1 | no | yes |
| 5 | `"(())"` | 2 | 2 | done → **record** | |
| 6 | `"()"` | 1 | 1 | yes | no |
| 7 | `"()("` | 2 | 1 | no | yes |
| 8 | `"()()"` | 2 | 2 | done → **record** | |

## Complexity

- **Time:** O(4ⁿ / √n). That's the growth of the Catalan number, the count of valid strings;
  each one costs O(n) to join, and the pruning means almost no dead branches.
- **Space:** O(n) for the stack and the recursion depth (output not counted).

Brute force: build all 2²ⁿ strings and check each in O(n), so O(n · 4ⁿ).

## Common mistakes

- Allowing `)` when `closed < n` instead of `closed < opened`: that produces strings like `")("`.
- Building new strings with `cur + "("` is fine too, but then don't also push/pop a stack.
- Forgetting to pop after the recursive call, so characters pile up across branches.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [generate-parentheses](https://leetcode.com/problems/generate-parentheses/)
