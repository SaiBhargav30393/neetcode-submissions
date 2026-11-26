class DLL:
    def __init__(self, val = -1,key=-1, prev= None, next = None):
        self.val=val
        self.key=key
        self.prev=prev
        self.next=next


class LRUCache:

    def __init__(self, capacity: int):
        self.head = DLL()
        self.tail = DLL()
        self.head.next=self.tail
        self.tail.prev=self.head
        self.capacity = capacity
        self.cache = {}

    #prevents from calling it from outside
    def _add(self, node):
        prv = self.tail.prev
        prv.next=node
        node.prev = prv
        node.next=self.tail
        self.tail.prev=node

    
    def _del(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        Nde = self.cache[key]
        self._del(Nde)
        self._add(Nde)
        return Nde.val
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self._del(self.cache[key])
        Nde = DLL(value, key)
        self.cache[key]=Nde
        self._add(Nde)
        if len(self.cache)>self.capacity:
            Nde = self.head.next
            del self.cache[Nde.key]
            self._del(Nde)
        
