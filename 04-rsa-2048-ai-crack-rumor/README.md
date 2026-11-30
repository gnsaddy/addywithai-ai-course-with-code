# toy_rsa.py: RSA with tiny primes

From the @addywithai video "Learn RSA-2048: Did AI Really Crack It?" (30 Nov 2026).

A tiny, standard-library-only RSA demo so you can see the math with numbers you can check by hand:
p = 61, q = 53, n = 3233, phi = 3120, e = 17, d = 2753; 65 encrypts to 2790 and decrypts back to 65.
It also splits 3233 by trial division and prints how many tries the same idea would need for 64, 512 and 2048-bit numbers.

**Educational only.** Never use this for real keys: real RSA needs huge random primes, padding (OAEP / PSS) and a vetted library.

## Run
```
python toy_rsa.py
```
Needs Python 3.8+ (for `pow(e, -1, phi)`). No packages.

## Real output
```
public (n=3233, e=17)  private d=2753
encrypt 65 -> 2790   decrypt 2790 -> 65
split 3233: (53, 61) in 0.000011s
  64-bit n: about 2^31 tries
 512-bit n: about 2^255 tries
2048-bit n: about 2^1023 tries
RSA-2048 n has 617 digits
```
(The time varies by machine.)
