#!/usr/bin/env python3
"""prime_tools - Prime number utilities: sieve, test, factorize, nth prime."""
import sys, math

def sieve(n):
    if n < 2: return []
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n+1, i):
                is_prime[j] = False
    return [i for i in range(n+1) if is_prime[i]]

def is_prime(n):
    if n < 2: return False
    if n < 4: return True
    if n % 2 == 0 or n % 3 == 0: return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i+2) == 0: return False
        i += 6
    return True

def factorize(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def nth_prime(n):
    count = 0
    candidate = 1
    while count < n:
        candidate += 1
        if is_prime(candidate):
            count += 1
    return candidate

def gcd(a, b):
    while b: a, b = b, a % b
    return a

def lcm(a, b):
    return a * b // gcd(a, b)

def test():
    primes = sieve(30)
    assert primes == [2,3,5,7,11,13,17,19,23,29]
    assert is_prime(2) and is_prime(17) and is_prime(97)
    assert not is_prime(0) and not is_prime(1) and not is_prime(15)
    assert factorize(12) == [2, 2, 3]
    assert factorize(17) == [17]
    assert factorize(100) == [2, 2, 5, 5]
    assert nth_prime(1) == 2
    assert nth_prime(10) == 29
    assert nth_prime(100) == 541
    assert gcd(12, 8) == 4
    assert lcm(4, 6) == 12
    assert sieve(1) == []
    print("All tests passed!")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("prime_tools: Prime utilities. Use --test")
