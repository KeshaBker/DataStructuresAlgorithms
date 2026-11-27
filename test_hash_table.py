
from hash_table import HashTable

h = HashTable(6)

# Добавление
h.add(10)
h.add(20)
h.add(30)

assert h.find(10) == True
assert h.find(20) == True
assert h.find(30) == True

# Проверка отсутствующего элемента
assert h.find(40) == False

# Проверка коллизии
h.add(1)
h.add(7)

assert h.find(1) == True
assert h.find(7) == True

# Удаление
h.delete(20)

assert h.find(20) == False
assert h.find(30) == True

print("Все тесты хеш-таблицы пройдены!")
