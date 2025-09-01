class HashItem:
    def __init__(self, key, value):
        self.key = key
        self.value = value

class HashTable:
    def __init__(self):
        self.size = 256
        self.count = 0
        self.slots = [None for items in range(self.size)]
        self.MAX_LOAD_FACTOR = 0.65
        self.prime_number = 5

    def _hash(self, key):
        j = 1
        sum = 0
        for ch in key:
            sum = sum + ord(ch) * j
            j = j + 1
        return sum % self.size

    def growth(self):
        New_Table = HashTable()
        New_Table.size = self.size * 2
        New_Table.slots = [None for items in range(New_Table.size)]

        for slot in self.slots:
            if slot is not None:
                New_Table.put(slot.key, slot.value)

        self.size = New_Table.size
        self.slots = New_Table.slots

    def check_growth(self):
        load_factor = self.count / self.size
        if load_factor > self.MAX_LOAD_FACTOR:
            self.growth()

    def put(self, key, value):
        self.check_growth()
        item = HashItem(key, value)
        h = self._hash(key)
        j = 1
        while self.slots[h] != None:
            if self.slots[h].key == key:
                 break
            h = (h + j*j) % self.size
            j = j + 1

        if self.slots[h] is None:
            self.count = self.count + 1
        self.slots[h] = item

    def get(self, key):
        h = self._hash(key)
        j = 1
        while self.slots[h] is not None:
            if self.slots[h].key == key:
                return self.slots[h].value
            h = (h + j*j) % self.size
            j = j + 1
        return None

    def _h2(self, key):
        return self.prime_number - self._hash(key) % self.prime_number

    def put_double_hashing(self, key, value):
        h = self._hash(key)
        h2 = self._h2(key)
        item = HashItem(key, value)
        for j in range(self.size):
            idx = (h + j * h2) % self.size
            if self.slots[idx] is None:
                self.slots[idx] = item
                self.count += 1
                return True
            elif self.slots[idx].key == key:
                self.slots[idx] = item
                return True
        return False

    def get_double_hashing(self, key):
        h = self._hash(key)
        h2 = self._h2(key)
        j = 1
        while self.slots[h] is not None:
            if self.slots[h].key == key:
                return self.slots[h].value
            h = (h + j * h2) % self.size
            j = j + 1
        return None

ht = HashTable()
ht.put("good", "eggs")
ht.put("better", "ham")
ht.put("best", "spam")
ht.put("ad", "do not")
ht.put("ga", "collide")
for key in ("good", "better", "best", "worst", "ad", "ga"):
    v = ht.get(key)
    print(v)
print("="*12)
ht = HashTable()
ht.put_double_hashing("good", "eggs")
ht.put_double_hashing("better", "spam")
ht.put_double_hashing("best", "cool")
ht.put_double_hashing("ad", "donot")
ht.put_double_hashing("ga", "collide")
ht.put_double_hashing("awd", "hello")
ht.put_double_hashing("addition", "ok")
for key in ("good", "better", "best", "worst", "ad", "ga"):
    v = ht.get_double_hashing(key)
    print(v)
print("The number of elements is: {}".format(ht.count))