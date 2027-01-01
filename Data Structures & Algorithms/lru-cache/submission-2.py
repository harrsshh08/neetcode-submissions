class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.data = {}
        self.order = []

    def get(self, key: int) -> int:
        # print(self.data)
        if key in self.data:
            val = self.data.get(key)
            self.order.remove(key)
            self.order.append(key)
            return val
        return -1    

    def put(self, key: int, value: int) -> None:
        if key in self.data:
            self.data[key] = value
            self.order.remove(key)
            self.order.append(key)
        else:
            self.data[key] = value
            self.order.append(key)

        if len(self.data) > self.capacity:
            del self.data[self.order[0]]
            self.order.remove(self.order[0])
