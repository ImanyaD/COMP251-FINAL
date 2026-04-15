class HashMap:
    def __init__(self, size=7):
        self.size = size
        self.count = 0
        self.table = []

        for i in range(self.size):
            self.table.append([])

    def hash_function(self, key):
        total = 0

        for char in key:
            total += ord(char)

        return total % self.size

    def load_factor(self):
        return self.count / self.size

    def insert(self, key, value):
        index = self.hash_function(key)
        bucket = self.table[index]

        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self.count += 1

        if self.load_factor() > 0.7:
            self.resize()

    def search(self, key):
        index = self.hash_function(key)
        bucket = self.table[index]

        for item in bucket:
            if item[0] == key:
                return item[1]

        return None

    def delete(self, key):
        index = self.hash_function(key)
        bucket = self.table[index]

        for i in range(len(bucket)):
            if bucket[i][0] == key:
                del bucket[i]
                self.count -= 1
                return True

        return False

    def resize(self):
        old_table = self.table
        self.size = self.size * 2 + 1
        self.table = []
        self.count = 0

        for i in range(self.size):
            self.table.append([])

        for bucket in old_table:
            for key, value in bucket:
                self.insert(key, value)

    def display(self):
        for i in range(self.size):
            print(i, "->", self.table[i])