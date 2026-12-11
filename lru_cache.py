class LRUCache:
    def __init__(self, size):
        self.size = size
        self.data = {}

    def get(self, key):
        if key not in self.data:
            return None

        num = self.data.pop(key)
        self.data[key] = num

        return num

    def put(self, key, num):
        if self.size <= 0:
            return

        if key in self.data:
            del self.data[key]

        elif len(self.data) >= self.size:
            old = next(iter(self.data))
            del self.data[old]

        self.data[key] = num


# Проверка
c = LRUCache(3)

c.put(1, 10)
c.put(2, 20)
c.put(3, 30)

print(c.get(1))

c.put(4, 40)

print(c.data)