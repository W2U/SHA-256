# =====================================================
# Part 1
# Message Padding + Message Schedule
# Made by suhaila
# =====================================================
class Suhaila:
    MASK = 0xFFFFFFFF

    def rotr(self, x, n):
        return ((x >> n) | (x << (32 - n))) & self.MASK

    def text_to_binary(self, text):
        data = text.encode("utf-8")
        return "".join(format(byte, "08b") for byte in data)

    def pad_binary(self, bits):
        original_length = len(bits)
        bits = bits + "1"
        while len(bits) % 512 != 448:
            bits = bits + "0"
        bits = bits + format(original_length, "064b")
        return bits

    def parse_blocks(self, padded_bits):
        return [padded_bits[i:i + 512] for i in range(0, len(padded_bits), 512)]

    def message_schedule(self, block):
        w = [int(block[i:i + 32], 2) for i in range(0, 512, 32)]

        for i in range(16, 64):
            s0 = self.rotr(w[i - 15], 7) ^ self.rotr(w[i - 15], 18) ^ (w[i - 15] >> 3)
            s1 = self.rotr(w[i - 2], 17) ^ self.rotr(w[i - 2], 19) ^ (w[i - 2] >> 10)
            w.append((w[i - 16] + s0 + w[i - 7] + s1) & self.MASK)

        return w

    def preprocess(self, text):
        bits = self.text_to_binary(text)
        padded = self.pad_binary(bits)
        blocks = self.parse_blocks(padded)
        return [self.message_schedule(b) for b in blocks]


# =====================================================
# Part 2
# Initial Hash Values + Compression + Hash Calculation + Final Output
# Made by Muhammed
# =====================================================
class Muhammed:
    def __init__(self):
        self.part1 = Suhaila()
        self.MASK = self.part1.MASK

        primes = self.first_primes(64)
        print(primes)

        self.H_INITIAL = [self.fraction_bits(p ** 0.5) for p in primes[:8]]
        print(self.H_INITIAL)
        self.K = [self.fraction_bits(p ** (1 / 3)) for p in primes]

    def first_primes(self, n):
        primes = []
        number = 2
        while len(primes) < n:
            if all(number % p != 0 for p in primes):
                primes.append(number)
            number += 1
        return primes

    def fraction_bits(self, x):
        return int((x % 1) * 2**32)

    def choose(self, e, f, g):
        return (e & f) ^ (~e & g)

    def majority(self, a, b, c):
        return (a & b) ^ (a & c) ^ (b & c)

    def sigma0(self, a):
        r = self.part1.rotr
        return r(a, 2) ^ r(a, 13) ^ r(a, 22)

    def sigma1(self, e):
        r = self.part1.rotr
        return r(e, 6) ^ r(e, 11) ^ r(e, 25)

    def compress(self, h, w):
        a, b, c, d, e, f, g, hh = h

        for i in range(64):
            temp1 = (hh + self.sigma1(e) + self.choose(e, f, g) + self.K[i] + w[i]) & self.MASK
            temp2 = (self.sigma0(a) + self.majority(a, b, c)) & self.MASK

            hh = g
            g = f
            f = e
            e = (d + temp1) & self.MASK
            d = c
            c = b
            b = a
            a = (temp1 + temp2) & self.MASK

        return [a, b, c, d, e, f, g, hh]

    def hash_calculation(self, text):
        schedules = self.part1.preprocess(text)
        h = self.H_INITIAL.copy()

        for w in schedules:
            result = self.compress(h, w)
            h = [(h[i] + result[i]) & self.MASK for i in range(8)]

        return h

    def final_output(self, h):
        return "".join(format(value, "08x") for value in h)

    def sha256(self, text):
        return self.final_output(self.hash_calculation(text))


def main():
    text = input("Enter the message you want to encrypt it: ")
    hasher = Muhammed()
    enc = hasher.sha256(text)

    print(f"Plain Text : {text}")
    print(f"SHA-256 : {enc}")

if __name__ == "__main__":
    main()