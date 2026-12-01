class ListNode:
    def __init__(self, key: int, val: int):
        self.key = key
        self.val = val
        self.freq = 1
        self.prev = None
        self.next = None

class LinkedList:
    def __init__(self):
        self.left = ListNode(0, 0)
        self.right = ListNode(0, 0)
        self.left.next = self.right
        self.right.prev = self.left
        self.size = 0

    def length(self) -> int:
        return self.size

    # insert at MRU end (right)
    def insert(self, node: ListNode) -> None:
        node.prev = self.right.prev
        node.next = self.right
        self.right.prev.next = node
        self.right.prev = node
        self.size += 1

    # unlink an arbitrary node in O(1)
    def remove(self, node: ListNode) -> ListNode:
        node.prev.next = node.next
        node.next.prev = node.prev
        node.prev = None
        node.next = None
        self.size -= 1
        return node

    # evict LRU node from left end in O(1)
    def remove_lru(self) -> Optional[ListNode]:
        if self.size == 0:
            return None
        return self.remove(self.left.next)

class LFUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.min_freq = 0
        self.nodes_map = {} # {key : node}
        self.lists_map = defaultdict(LinkedList) # {frequency : LinkedList}

    def update_frequency(self, node: ListNode) -> None:
        freq = node.freq
        self.lists_map[freq].remove(node)

        if freq == self.min_freq and self.lists_map[freq].length() == 0:
            self.min_freq += 1

        node.freq += 1
        self.lists_map[node.freq].insert(node)

    def get(self, key: int) -> int:
        if key not in self.nodes_map:
            return -1
        
        node = self.nodes_map[key]
        self.update_frequency(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if self.cap == 0:
            return

        if key in self.nodes_map:
            node = self.nodes_map[key]
            node.val = value
            self.update_frequency(node)
            return

        if len(self.nodes_map) == self.cap:
            evicted = self.lists_map[self.min_freq].remove_lru()
            self.nodes_map.pop(evicted.key)

        node = ListNode(key, value)
        self.nodes_map[key] = node
        self.lists_map[1].insert(node)
        self.min_freq = 1

"""
- Time Complexity: O(1) for both get and put.
- Space Complexity: O(C), where C is the capacity.
"""