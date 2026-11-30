# toy_rsa.py: RSA with tiny primes, so you can SEE the math. Never use for real keys.
import time

p, q = 61, 53                    # two secret primes
n = p * q                        # public modulus: 3233
phi = (p - 1) * (q - 1)          # secret: 3120
e = 17                           # public exponent
d = pow(e, -1, phi)              # private exponent: 2753

m = 65                           # the message, as a number
c = pow(m, e, n)                 # encrypt: m^e mod n
back = pow(c, d, n)              # decrypt: c^d mod n
print(f"public (n={n}, e={e})  private d={d}")
print(f"encrypt {m} -> {c}   decrypt {c} -> {back}")

def split(n):                    # trial division: try odd numbers up to sqrt(n)
    f = 3
    while f * f <= n:
        if n % f == 0:
            return f, n // f
        f += 2

t = time.perf_counter()
print("split 3233:", split(n), f"in {time.perf_counter() - t:.6f}s")
for bits in (64, 512, 2048):     # trial division needs about sqrt(n) / 2 tries
    print(f"{bits:>4}-bit n: about 2^{bits // 2 - 1} tries")
print("RSA-2048 n has", len(str(2 ** 2047)), "digits")
