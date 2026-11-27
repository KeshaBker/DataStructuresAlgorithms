
class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    # Хэш-функция
    def hash_func(self, key):
        return key % self.size

    # Добавление
    def add(self, key):
        index = self.hash_func(key)

        for i in range(self.size):
            current = (index + i) % self.size

            if self.table[current] == key:
                return

            if self.table[current] is None:
                self.table[current] = key
                return

        raise OverflowError("Таблица заполнена")

    # Поиск
    def find(self, key):
        index = self.hash_func(key)

        for i in range(self.size):
            current = (index + i) % self.size

            if self.table[current] is None:
                return False

            if self.table[current] == key:
                return True

        return False

    # Удаление
    def delete(self, key):
        index = self.hash_func(key)

        for i in range(self.size):
            current = (index + i) % self.size

            if self.table[current] is None:
                return False

            if self.table[current] == key:
                self.table[current] = None

                next_index = (current + 1) % self.size

                while self.table[next_index] is not None:
                    value = self.table[next_index]
                    self.table[next_index] = None
                    self.add(value)

                    next_index = (next_index + 1) % self.size

                return True

        return False
