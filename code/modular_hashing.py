"""gcd, modular inverses, modular exponentiation and a tiny hash table. Standard library only."""
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def egcd(a, b):
    """Returns (g, x, y) with a*x + b*y = g = gcd(a, b)."""
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def modinv(a, m):
    g, x, _ = egcd(a % m, m)
    if g != 1:
        raise ValueError(f"{a} has no inverse mod {m}")
    return x % m


def modpow(base, exp, mod):
    result = 1
    base %= mod
    while exp:
        if exp & 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp >>= 1
    return result


class HashTable:
    """Separate chaining, for demonstrating collisions (not for production use)."""

    def __init__(self, size=8):
        self.size = size
        self.buckets = [[] for _ in range(size)]
        self.collisions = 0

    def _index(self, key):
        return hash(key) % self.size

    def put(self, key, value):
        index = self._index(key)
        for i, (k, _) in enumerate(self.buckets[index]):
            if k == key:
                self.buckets[index][i] = (key, value)
                return
        if self.buckets[index]:
            self.collisions += 1
        self.buckets[index].append((key, value))

    def get(self, key, default=None):
        for k, v in self.buckets[self._index(key)]:
            if k == key:
                return v
        return default


def main():
    print("gcd(252, 105) =", gcd(252, 105))
    print("inverse of 7 mod 26 =", modinv(7, 26), "check:", (7 * modinv(7, 26)) % 26)
    print("3^10 mod 7 =", modpow(3, 10, 7))
    print("3^100 mod 11 =", modpow(3, 100, 11))

    table = HashTable(size=4)
    for i in range(10):
        table.put(f"key{i}", i)
    print("\nhash table size 4 with 10 keys, collisions recorded:", table.collisions)
    print("lookup key7 ->", table.get("key7"))


if __name__ == "__main__":
    main()
