class Jar:
    def __init__(self, capacity=12):
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError("Capacity must be a non-negative integer")
        self._capacity = capacity
        self._size = 0

    def __str__(self):
        return "🍪" * self.size

    def deposit(self, n):
        """Add n cookies; raise ValueError if the jar would overflow."""
        self._check_amount(n)
        if self.size + n > self.capacity:
            raise ValueError("Not enough room in the jar")
        self._size += n

    def withdraw(self, n):
        """Remove n cookies; raise ValueError if there aren't enough."""
        self._check_amount(n)
        if n > self.size:
            raise ValueError("Not enough cookies in the jar")
        self._size -= n

    @staticmethod
    def _check_amount(n):
        # Helper: deposits and withdrawals must be non-negative integers
        if not isinstance(n, int) or n < 0:
            raise ValueError("Number of cookies must be a non-negative integer")

    @property
    def capacity(self):
        """Maximum number of cookies the jar can hold (read-only)."""
        return self._capacity

    @property
    def size(self):
        """Number of cookies currently in the jar (read-only)."""
        return self._size


def main():
    # Small demo: fill the jar, eat some cookies, print the result
    jar = Jar()
    print(f"Capacity: {jar.capacity}")
    jar.deposit(5)
    jar.withdraw(2)
    print(jar)


if __name__ == "__main__":
    main()
