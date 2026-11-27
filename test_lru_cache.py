
from lru_cache import LRUCache


def test_put():
    cache = LRUCache(3)

    cache.put("A", 10)

    assert cache.get("A") == 10


def test_get():
    cache = LRUCache(3)

    cache.put("A", 10)
    cache.put("B", 20)

    assert cache.get("B") == 20


def test_missing():
    cache = LRUCache(3)

    assert cache.get("A") is None


def test_update():
    cache = LRUCache(3)

    cache.put("A", 10)
    cache.put("A", 50)

    assert cache.get("A") == 50


def test_delete_oldest():
    cache = LRUCache(2)

    cache.put("A", 10)
    cache.put("B", 20)

    cache.put("C", 30)

    assert cache.get("A") is None
    assert cache.get("B") == 20
    assert cache.get("C") == 30


def test_recent_element():
    cache = LRUCache(2)

    cache.put("A", 10)
    cache.put("B", 20)

    cache.get("A")

    cache.put("C", 30)

    assert cache.get("A") == 10
    assert cache.get("B") is None
