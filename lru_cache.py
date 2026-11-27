
class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.order = []

    # Получение элемента
    def get(self, key):
        if key not in self.cache:
            return None

        # Перемещаем элемент в конец списка
        self.order.remove(key)
        self.order.append(key)

        return self.cache[key]

    # Добавление элемента
    def put(self, key, value):
        # Если элемент уже существует
        if key in self.cache:
            self.order.remove(key)

        # Если кэш заполнен
        elif len(self.cache) >= self.capacity:
            old_key = self.order.pop(0)
            del self.cache[old_key]

        # Добавляем новый элемент
        self.cache[key] = value
        self.order.append(key)
