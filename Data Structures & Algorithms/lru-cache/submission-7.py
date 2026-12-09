# We build a LRU cache using nodes to make a doubly linked
# list. We will have two nodes on each side to quickly get
# the most recently used and least recently used nodes
# We will also use a dictionary to keep track of keys in our
# cache and the nodes they correlate to

class Node:
    def __init__(self, key, value):
        self.key = key
        self.val = value
        self.next, self.prev = None, None

class LRUCache:

    def __init__(self, capacity: int):
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.next, self.right.prev = self.right, self.left
        self.cache = {}
        self.cap = capacity
    
    def insert(self, node):
        prev, nxt = self.right.prev, self.right
        node.next, node.prev = nxt, prev
        prev.next = nxt.prev = node
    
    def remove(self, node):
        prev, nxt = node.prev, node.next
        node.prev.next, nxt.prev = nxt, prev

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.remove(node)
        self.insert(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])

        if len(self.cache) > self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]        