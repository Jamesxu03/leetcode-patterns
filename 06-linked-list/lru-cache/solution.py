"""
LRU Cache | NeetCode 150 | Linked List | Medium | LeetCode #146
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: a hash map gives O(1) lookup of a key's node; a doubly linked list keeps
nodes in usage order (least recent next to the left dummy, most recent next to
the right dummy). Every get/put moves the node to the right end; when over
capacity, evict the node next to the left dummy.
Time O(1) per operation, space O(capacity).
"""


class Node:
    def __init__(self, key: int, val: int):
        self.key, self.val = key, val
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        # Step 1: map key -> node, plus two dummy ends of a doubly linked list
        self.cap = capacity
        self.cache = {}
        self.left, self.right = Node(0, 0), Node(0, 0)   # left = LRU side, right = MRU side
        self.left.next, self.right.prev = self.right, self.left

    # Step 2: two O(1) list helpers: unlink a node, and insert a node at the MRU end
    def _remove(self, node: Node) -> None:
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev

    def _insert(self, node: Node) -> None:
        prev, nxt = self.right.prev, self.right
        prev.next = nxt.prev = node
        node.prev, node.next = prev, nxt

    def get(self, key: int) -> int:
        # Step 3: a hit becomes the most recently used
        if key in self.cache:
            node = self.cache[key]
            self._remove(node)
            self._insert(node)
            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        # Step 4: replace any old node, insert the new one at the MRU end
        if key in self.cache:
            self._remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self._insert(self.cache[key])
        # Step 5: over capacity -> evict the least recently used node
        if len(self.cache) > self.cap:
            lru = self.left.next
            self._remove(lru)
            del self.cache[lru.key]


if __name__ == "__main__":
    c = LRUCache(2)
    c.put(1, 10)
    c.put(2, 20)
    assert c.get(1) == 10          # 1 is now most recent, 2 is least recent
    c.put(3, 30)                   # over capacity -> evicts 2
    assert c.get(2) == -1
    assert c.get(3) == 30
    c.put(1, 11)                   # update an existing key (no eviction)
    assert c.get(1) == 11
    c.put(4, 40)                   # evicts 3 (1 was used more recently)
    assert c.get(3) == -1 and c.get(4) == 40 and c.get(1) == 11

    one = LRUCache(1)              # capacity 1
    one.put(5, 50)
    one.put(6, 60)
    assert one.get(5) == -1 and one.get(6) == 60
    print("all tests passed")
