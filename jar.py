class Jar:
    def __init__(self, capacity=12):
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError
        self._capacity = capacity
        self._size = 0

    def __str__(self):
        return "🍪" * self.size

    def deposit(self, n):
        self._check_amount(n)
        if self.size + n > self.capacity:
            raise ValueError
        self._size += n

    def withdraw(self, n):
        self._check_amount(n)
        if n > self.size:
            raise ValueError
        self._size -= n

    @staticmethod
    def _check_amount(n):
        if not isinstance(n, int) or n < 0:
            raise ValueError

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size


def main():
    jar = Jar()
    print(f"Capacity: {jar.capacity}")
    jar.deposit(5)
    jar.withdraw(2)
    print(jar)


if __name__ == "__main__":
    main()
