class MyHashTable:
    _DELETED = object()

    def __init__(self, capacity=11):
        self.capacity = capacity
        self.table = [None] * self.capacity
        self.size = 0

    def _rehash(self):
        old_table = self.table

        new_capacity = self.capacity * 2
        while True:
            divisors = 0
            for i in range(1, new_capacity + 1):
                if new_capacity % i == 0:
                    divisors += 1
            if divisors == 2:
                break
            new_capacity += 1

        self.capacity = new_capacity
        self.table = [None] * self.capacity
        self.size = 0

        for item in old_table:
            if item is not None and item is not self._DELETED:
                self.put(item[0], item[1])


    def put(self, key, value):
        if (self.size + 1) / self.capacity > 0.7:
            self._rehash()


        hash1 = hash(key) % self.capacity
        hash2 = 1 + (hash(key) % (self.capacity - 1))
        deleted_index = None

        for i in range(self.capacity):
            index = (hash1 + i * hash2) % self.capacity
            current_item = self.table[index]

            if current_item is None:
                if deleted_index is not None:
                    self.table[deleted_index] = (key, value)
                else:
                    self.table[index] = (key, value)
                self.size += 1
                return

            if current_item is self._DELETED:
                if deleted_index is None:
                    deleted_index = index
                continue

            if current_item[0] == key:
                self.table[index] = (key, value)
                return

    def get(self, key):
        hash1 = hash(key) % self.capacity
        hash2 = 1 + (hash(key) % (self.capacity - 1))

        for i in range(self.capacity):
            index = (hash1 + i * hash2) % self.capacity
            current_item = self.table[index]

            if current_item is None:
                raise KeyError(f"Ключ '{key}' не знайдено")

            if current_item is self._DELETED:
                continue

            if current_item[0] == key:
                return current_item[1]

        raise KeyError(f"Ключ '{key}' не знайдено")

    def remove(self, key):
        hash1 = hash(key) % self.capacity
        hash2 = 1 + (hash(key) % (self.capacity - 1))

        for i in range(self.capacity):
            index = (hash1 + i * hash2) % self.capacity
            current_item = self.table[index]

            if current_item is None:
                raise KeyError(f"Ключ '{key}' не знайдено")

            if current_item is self._DELETED:
                continue

            if current_item[0] == key:
                self.table[index] = self._DELETED
                self.size -= 1
                return

        raise KeyError(f"Ключ '{key}' не знайдено")

    def __len__(self):
        return self.size

    def __setitem__(self, key, value):
        self.put(key, value)

    def __getitem__(self, key):
        return self.get(key)

    def __iter__(self):
        for item in self.table:
            if item is not None and item is not self._DELETED:
                yield item[0]

    def items(self):
        for item in self.table:
            if item is not None and item is not self._DELETED:
                yield item