# LeetCode Patterns — learning plan and solutions

I'm working through the **NeetCode 150** in **Python**, one pattern at a time. For every
problem I draw it, solve it, step through my code, and write it up in my own words. Each
pattern ends with a short explanation with diagrams.

**What's in each problem folder** (e.g. [`01-arrays-hashing/two-sum/`](01-arrays-hashing/two-sum/)):

| File | What it is | Who wrote it |
|---|---|---|
| `README.md` | The problem explained, key idea, step-by-step approach, Mermaid diagram, trace table, complexity, common mistakes | AI-assisted worked example |
| `solution.py` | The reference solution with step labels and tests (`python3 solution.py`) | AI-assisted worked example |
| `attempt.py` | My own timed attempt, written before reading the worked example | Me |

> The worked examples are study references, kept separate from my own work. What I solved
> myself is counted only from my log ([`tracker/log.csv`](tracker/log.csv)) and my `attempt.py` files.
> Problem statements are explained in my own words rather than copied from LeetCode.

---

## 1. The method

Five habits, each backed by learning research (sources at the bottom):

| Habit | What I do | Why |
|---|---|---|
| **Pattern first** | Study one category at a time, in roadmap order (below) | Problems in a random order mix patterns, so none of them sticks |
| **Draw before coding** | Sketch a small example in Excalidraw: pointers, window, tree, table | A diagram paired with words is remembered better than words alone, *if* the diagram shows the mechanism and isn't decoration |
| **Step through the code** | Run the solution in Python Tutor; watch the algorithm in VisuAlgo | I see what every variable is at every line, instead of guessing |
| **Label the steps** | Every solution has `# Step 1: …` comments naming the subgoal | Subgoal labels improved programming problem-solving in controlled studies |
| **Spaced redo** | Re-solve each problem from scratch after 1, 3, 7 and 21 days | Spaced retrieval beats re-reading and beats cramming |

Rules I keep: a 25-minute timer, no hints before 20 minutes, and I talk through my approach out loud.

---

## 2. Roadmap (order of patterns)

The real [NeetCode roadmap](https://neetcode.io/roadmap), redrawn with my progress on each
topic. Learn the topic above a line before the one below it. The picture updates itself as I log problems.

![NeetCode 150 roadmap with my progress](tracker/roadmap.svg)

All 150 problems with LeetCode links, ticked as I go: **[neetcode150.md](neetcode150.md)**

### Phases (at about 2 hours a day, ~10 problems a week)

| Phase | Categories | Problems | Rough length |
|---|---|---|---|
| 1. Foundations | Arrays & Hashing, Two Pointers, Sliding Window, Stack, Binary Search | 33 | 3–4 weeks |
| 2. Structures | Linked List, Trees, Tries, Heap / Priority Queue, Backtracking | 46 | 4–5 weeks |
| 3. Graphs and DP | Graphs, Advanced Graphs, 1-D DP | 31 | 3 weeks |
| 4. The rest | 2-D DP, Greedy, Intervals, Math & Geometry, Bit Manipulation | 40 | 4 weeks |

At the end of every phase: one **timed test** (3 unseen Mediums, 25 min each, explained out
loud) and one **mock interview** with a classmate on Excalidraw. Results go in
[`log/timed-tests.md`](log/timed-tests.md).

---

## 3. Daily session (about 2 hours)

```mermaid
flowchart LR
    R["Redo 1 problem from the review queue"] --> D["Draw a small example in Excalidraw"]
    D --> S["Solve with a 25-min timer, talking out loud"]
    S --> V{"Solved?"}
    V -->|"yes"| W["Write up: code, step labels, diagram"]
    V -->|"stuck at 20 min"| H["Take a hint, then step through it in Python Tutor"]
    H --> W
    W --> Q["Add it to the review queue"]
    Q --> N["Second problem, same loop"]
```

| Time | Block |
|---|---|
| 10 min | **Review**: redo the problem due today in [`review.md`](review.md), from a blank file |
| 10 min | **Draw**: the example input, then how the pointers, window, stack or table change step by step |
| 25 min | **Solve**: timer on, explain out loud as if in an interview |
| 15 min | **Visualise**: paste my code and a small test into Python Tutor and step through it; for a new data structure, watch it in VisuAlgo first |
| 20 min | **Write up**: solution file from the [template](templates/solution.py), export the diagram |
| 40 min | **Second problem**: same loop, shorter write-up |
| Weekend | LeetCode weekly contest, and the pattern explanation when a category is finished |

---

## 4. Visual toolkit

| Tool | What I use it for | Where it goes in the repo |
|---|---|---|
| [Excalidraw](https://excalidraw.com) | Arrays with pointer arrows, sliding windows, stack states, DP tables, the tree at each recursion step. Also mock interviews: many companies use it as their interview whiteboard | Export as PNG **with "Embed scene" ticked**, saved as `diagrams/<id>-<name>.excalidraw.png`. The file shows as an image on GitHub and can be opened again in Excalidraw to edit |
| [Mermaid](https://mermaid.live) | Decision trees for backtracking, recursion call trees, graphs, flowcharts of an algorithm. GitHub draws them straight from text in a markdown file | Inside each pattern's `README.md` in a ```` ```mermaid ```` block; test it at mermaid.live first |
| [Python Tutor](https://pythontutor.com) | Step through *my own* solution line by line, especially when it's wrong | Tick "Python Tutor: yes" in the solution header |
| [VisuAlgo](https://visualgo.net) | Watch a standard algorithm before coding it: heaps, BST, graph traversal, sorting, union-find | Link the page in the pattern explanation |

### What to draw for each pattern

| Pattern | Draw this | Tool |
|---|---|---|
| Arrays & Hashing | The hash map filling up as you scan the array | Excalidraw |
| Two Pointers | The array with `L` and `R` arrows, one row per step | Excalidraw |
| Sliding Window | A bracket over the array that grows and shrinks; the window state beside it | Excalidraw |
| Stack | The stack drawn sideways after each push and pop (monotonic stack) | Excalidraw |
| Binary Search | `lo`, `mid`, `hi` with the discarded half shaded out | Excalidraw |
| Linked List | Boxes and arrows **before and after** the pointers are rewired | Excalidraw |
| Trees | The tree, with recursive calls numbered in the order they happen | Excalidraw or Mermaid |
| Tries | The trie after inserting 3–4 words | Mermaid |
| Heap | The array and its tree view side by side | VisuAlgo, then Excalidraw |
| Backtracking | The decision tree: choose, explore, un-choose; pruned branches crossed out | Mermaid |
| Graphs | The graph with BFS layers or DFS order numbered | Mermaid |
| Intervals | Intervals drawn as bars on a number line | Excalidraw |
| 1-D / 2-D DP | The table filled cell by cell, with arrows to the cells each one depends on | Excalidraw |

### Which pattern? (my decision flowchart)

I update this as I learn. It's the first thing to check when a problem is new.

```mermaid
flowchart TD
    Q["New problem"] --> A{"Sorted input, or a yes/no answer that flips once?"}
    A -->|"yes"| BS["Binary search"]
    A -->|"no"| B{"Best contiguous subarray or substring?"}
    B -->|"yes"| SW["Sliding window"]
    B -->|"no"| C{"Pairs or triplets in an array?"}
    C -->|"yes"| TP["Two pointers, or hash map"]
    C -->|"no"| D{"List all combinations, subsets or permutations?"}
    D -->|"yes"| BT["Backtracking"]
    D -->|"no"| E{"Tree, grid or graph?"}
    E -->|"yes"| G["DFS or BFS"]
    E -->|"no"| F{"Top k, or repeatedly take the min or max?"}
    F -->|"yes"| H["Heap"]
    F -->|"no"| I{"Count the ways, or the best value over choices?"}
    I -->|"yes"| DP["Dynamic programming"]
    I -->|"no"| J{"Next greater element, or matching brackets?"}
    J -->|"yes"| ST["Stack"]
    J -->|"no"| HM["Brute force first, then speed it up with a hash map"]
```

---

## 5. Repo layout

```
leetcode-patterns/
├── README.md                     ← this plan + progress
├── neetcode150.md                ← all 150 problems: worked example + my progress
├── review.md                     ← spaced-redo queue (generated)
├── tracker/                      ← log.csv, neetcode150.csv, scripts, charts
├── log/
│   └── timed-tests.md            ← baseline, phase tests, contests, mock interviews
├── templates/
│   ├── solution.py
│   └── pattern-explanation.md
└── 01-arrays-hashing/
    ├── README.md                 ← the pattern explanation, with diagrams
    └── two-sum/
        ├── README.md             ← problem, rationale, diagrams (worked example)
        ├── solution.py           ← reference solution + tests (worked example)
        └── attempt.py            ← my own attempt
```

One folder per category, numbered in roadmap order (`01-…` to `18-…`).

---

## 6. Progress tracker

Everything below is generated by [`tracker/update.py`](tracker/update.py) and refreshed by a
GitHub Action on every push and once a day. Don't edit between the markers.

**To log a problem**, add one line to [`tracker/log.csv`](tracker/log.csv) (edit it on GitHub or locally):

```csv
date,number,title,slug,difficulty,category,minutes,hint,redos,notes
2026-12-09,1,,two-sum,,,14,no,0,
```

The `slug` is the last part of the LeetCode URL (`leetcode.com/problems/two-sum/` → `two-sum`).
For NeetCode 150 problems the title, difficulty and category are filled in from
[`tracker/neetcode150.csv`](tracker/neetcode150.csv), so they can stay empty. Save my own code as
`attempt.py` in the problem's folder (e.g. `01-arrays-hashing/two-sum/attempt.py`) and the checklist links it. The daily activity before I started logging
(from 7 Oct 2026) is imported from my public LeetCode profile by
[`tracker/fetch_leetcode.py`](tracker/fetch_leetcode.py): real submission counts per day, not estimates.

<!-- PROGRESS:START -->
_Last updated 09 Dec 2026 by `tracker/update.py`._

| Since 07 Oct 2026 | |
|---|---|
| Worked examples written (solution, rationale, diagram) | 150 / 150 |
| NeetCode 150 solved by me (from my log) | 0 / 150 (Easy 0, Medium 0, Hard 0) |
| Other problems logged | 0 |
| Days active | 0 of 64 |
| Current streak | 0 days |
| Longest streak | 0 days |

![NeetCode 150 roadmap with my progress](tracker/roadmap.svg)

Every problem, with its worked example and my progress: **[neetcode150.md](neetcode150.md)**

![Daily activity](tracker/heatmap.svg)

![Activity per week](tracker/weekly.svg)

| # | Category | Worked examples | Solved by me | Explanation |
|---|---|---|---|---|
| 01 | Arrays & Hashing | 9 / 9 ✅ | 0 / 9 | [Arrays & Hashing pattern](01-arrays-hashing/README.md) |
| 02 | Two Pointers | 5 / 5 ✅ | 0 / 5 | [Two Pointers pattern](02-two-pointers/README.md) |
| 03 | Sliding Window | 6 / 6 ✅ | 0 / 6 | [Sliding Window pattern](03-sliding-window/README.md) |
| 04 | Stack | 6 / 6 ✅ | 0 / 6 | [Stack pattern](04-stack/README.md) |
| 05 | Binary Search | 7 / 7 ✅ | 0 / 7 | [Binary Search pattern](05-binary-search/README.md) |
| 06 | Linked List | 11 / 11 ✅ | 0 / 11 | [Linked List pattern](06-linked-list/README.md) |
| 07 | Trees | 15 / 15 ✅ | 0 / 15 | [Trees pattern](07-trees/README.md) |
| 08 | Tries | 3 / 3 ✅ | 0 / 3 | [Tries pattern](08-tries/README.md) |
| 09 | Heap / Priority Queue | 7 / 7 ✅ | 0 / 7 | [Heap / Priority Queue pattern](09-heap-priority-queue/README.md) |
| 10 | Backtracking | 10 / 10 ✅ | 0 / 10 | [Backtracking pattern](10-backtracking/README.md) |
| 11 | Graphs | 13 / 13 ✅ | 0 / 13 | [Graphs pattern](11-graphs/README.md) |
| 12 | Advanced Graphs | 6 / 6 ✅ | 0 / 6 | [Advanced Graphs pattern](12-advanced-graphs/README.md) |
| 13 | 1-D Dynamic Programming | 12 / 12 ✅ | 0 / 12 | [1-D Dynamic Programming pattern](13-1-d-dynamic-programming/README.md) |
| 14 | 2-D Dynamic Programming | 11 / 11 ✅ | 0 / 11 | [2-D Dynamic Programming pattern](14-2-d-dynamic-programming/README.md) |
| 15 | Greedy | 8 / 8 ✅ | 0 / 8 | [Greedy pattern](15-greedy/README.md) |
| 16 | Intervals | 6 / 6 ✅ | 0 / 6 | [Intervals pattern](16-intervals/README.md) |
| 17 | Math & Geometry | 8 / 8 ✅ | 0 / 8 | [Math & Geometry pattern](17-math-geometry/README.md) |
| 18 | Bit Manipulation | 7 / 7 ✅ | 0 / 7 | [Bit Manipulation pattern](18-bit-manipulation/README.md) |
| | **Total** | **150 / 150** | **0 / 150** | **18 / 18** |
<!-- PROGRESS:END -->

---

## 7. What I measure

- **Main:** how many of 3 unseen Mediums I solve in 25 minutes each, and how long they take, compared with my baseline.
- **Contests:** weekly contest ranking over time.
- **Output:** pattern explanations published (target: one per category).
- **Communication:** mock interview score out of 5 for clarity, structure and use of hints.

---

## Sources

- Pattern-first study: [Masai School: LeetCode patterns roadmap](https://www.masaischool.com/resources/leetcode-patterns-roadmap), [Educative: NeetCode roadmap](https://www.educative.io/blog/neetcode-roadmap)
- Diagrams plus words (dual coding), and when visuals don't help: [Ambition Institute summary of the 2026 meta-analysis](https://www.ambition.org.uk/when-and-how-to-use-dual-coding-effectively-in-teaching/), [Structural Learning: when visuals backfire](https://www.structural-learning.com/post/dual-coding)
- Subgoal labels in programming: [Margulieux et al., International Journal of STEM Education (2020)](https://stemeducationjournal.springeropen.com/articles/10.1186/s40594-020-00222-7)
- Spaced retrieval practice: [Latimier et al., meta-analysis (2021)](https://link.springer.com/10.1007/s10648-020-09572-8), [Nature Reviews Psychology (2022)](https://www.nature.com/articles/s44159-022-00089-1)
- Tools: [VisuAlgo](https://visualgo.net), [Python Tutor](https://pythontutor.com), [Mermaid on GitHub](https://www.freecodecamp.org/news/how-to-add-diagrams-to-github-readme/), [Excalidraw for interviews](https://plus.excalidraw.com/use-cases/job-interviews-and-hiring)
