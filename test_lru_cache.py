from lru_cache import LRUCache


# Проверка добавления
def test_put():
    c = LRUCache(3)
    c.put(1, 10)
    assert c.get(1) == 10


# Проверка отсутствующего элемента
def test_get():
    c = LRUCache(3)
    assert c.get(5) is None


# Проверка удаления старого элемента
def test_delete():
    c = LRUCache(2)

    c.put(1, 10)
    c.put(2, 20)
    c.put(3, 30)

    assert c.get(1) is None
    assert c.get(3) == 30


# Проверка обновления порядка
def test_order():
    c = LRUCache(2)

    c.put(1, 10)
    c.put(2, 20)

    c.get(1)
    c.put(3, 30)

    assert c.get(2) is None
    assert c.get(1) == 10


# Проверка обновления значения
def test_update():
    c = LRUCache(2)

    c.put(1, 10)
    c.put(1, 50)

    assert c.get(1) == 50