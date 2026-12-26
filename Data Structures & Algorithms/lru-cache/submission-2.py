class ListNode:

    def __init__(self, key =0, value=0, next = None, prev = None):
        self.key =key
        self.value = value
        self.next = next
        self.prev = prev


class LRUCache:



    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache ={}
        self.head = ListNode()
        self.tail = ListNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _add_node(self, node):

        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def _remove_node(self, node):

        node.prev.next = node.next
        node.next.prev = node.prev

    def _move_to_head(self, node):
        self._remove_node(node)
        self._add_node(node)
        

    def _pop_tail(self):
        node = self.tail.prev
        self._remove_node(node)
        return node
              


        

    def get(self, key: int) -> int:

        node = self.cache.get(key)
        if node:

            self._move_to_head(node)
            return node.value

        else:
            return -1
        

    def put(self, key: int, value: int) -> None:

        node = self.cache.get(key)
        if node:

            node.value = value
            self._move_to_head(node)

        else:

            new_node = ListNode(key, value)

            if len(self.cache) >= self.capacity:

                node = self._pop_tail()
                del self.cache[node.key]

            self.cache[key] = new_node
            self._add_node(new_node)
        
