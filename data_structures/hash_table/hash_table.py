"""
Hash Table — Theory & Practice
================================

THEORY
------
A hash table (hash map) maps keys to values using a **hash function**
that converts each key to an integer index into a backing array.

Ideal behaviour: O(1) average-case insert, lookup, and delete.

Hash function requirements
--------------------------
  1. Deterministic   — same key always produces same hash
  2. Uniform         — spread keys evenly across buckets
  3. Fast to compute

Collision handling
------------------
Two keys can hash to the same bucket (a *collision*).  Common strategies:

  • Separate Chaining (used here):
      Each bucket holds a linked list (or Python list) of key-value pairs.
      Worst case O(n) if all keys collide; average O(1) with a good hash.

  • Open Addressing (linear probing, quadratic probing, double hashing):
      On collision, probe for the next free slot in the array.

Load factor  λ = n / m   (n = items, m = buckets)
A high load factor → more collisions.  Rehash (resize) when λ > threshold.

Time complexities (average)
---------------------------
  insert   O(1)
  lookup   O(1)
  delete   O(1)

Python's built-in dict is a highly optimised hash table.
This implementation is for learning purposes.
"""


class HashTable:
    """
    Hash table using separate chaining for collision resolution.

    Parameters
    ----------
    capacity : initial number of buckets (default 16)
    """

    _LOAD_FACTOR_THRESHOLD = 0.75

    def __init__(self, capacity=16):
        self._capacity = capacity
        self._size = 0
        self._buckets = [[] for _ in range(self._capacity)]

    # ── Hash function ───────────────────────────

    def _hash(self, key):
        """Map a key to a bucket index using Python's built-in hash."""
        return hash(key) % self._capacity

    # ── Core operations ─────────────────────────

    def set(self, key, value):
        """Insert or update a key-value pair."""
        index = self._hash(key)
        bucket = self._buckets[index]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)  # update existing
                return
        bucket.append((key, value))        # new entry
        self._size += 1
        if self._load_factor() > self._LOAD_FACTOR_THRESHOLD:
            self._resize()

    def get(self, key, default=None):
        """Return the value for *key*, or *default* if not found."""
        index = self._hash(key)
        for k, v in self._buckets[index]:
            if k == key:
                return v
        return default

    def delete(self, key):
        """Remove *key* from the table. Raises KeyError if absent."""
        index = self._hash(key)
        bucket = self._buckets[index]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self._size -= 1
                return
        raise KeyError(key)

    def __contains__(self, key):
        index = self._hash(key)
        return any(k == key for k, _ in self._buckets[index])

    def __setitem__(self, key, value):
        self.set(key, value)

    def __getitem__(self, key):
        result = self.get(key)
        if result is None and key not in self:
            raise KeyError(key)
        return result

    # ── Resize (rehash) ─────────────────────────

    def _load_factor(self):
        return self._size / self._capacity

    def _resize(self):
        """Double the capacity and rehash all existing entries."""
        old_buckets = self._buckets
        self._capacity *= 2
        self._buckets = [[] for _ in range(self._capacity)]
        self._size = 0
        for bucket in old_buckets:
            for key, value in bucket:
                self.set(key, value)

    # ── Iteration helpers ───────────────────────

    def keys(self):
        for bucket in self._buckets:
            for k, _ in bucket:
                yield k

    def values(self):
        for bucket in self._buckets:
            for _, v in bucket:
                yield v

    def items(self):
        for bucket in self._buckets:
            yield from bucket

    def __len__(self):
        return self._size

    def __repr__(self):
        pairs = ", ".join(f"{k!r}: {v!r}" for k, v in self.items())
        return "{" + pairs + "}"


# ──────────────────────────────────────────────
# Demo
# ──────────────────────────────────────────────

if __name__ == "__main__":
    ht = HashTable(capacity=4)  # small capacity to trigger resize quickly

    print("=== Hash Table ===")
    ht["name"] = "Alice"
    ht["age"] = 30
    ht["city"] = "Hanoi"
    ht["country"] = "Vietnam"
    ht["score"] = 95

    print("Contents:", ht)
    print("get 'name':", ht.get("name"))
    print("get 'missing' (default):", ht.get("missing", "N/A"))

    ht["age"] = 31
    print("After updating age to 31:", ht.get("age"))

    ht.delete("city")
    print("After deleting 'city':", ht)
    print("Size:", len(ht))
    print("Keys:", list(ht.keys()))
