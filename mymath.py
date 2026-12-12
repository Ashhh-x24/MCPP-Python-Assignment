"""Q3: Module containing reusable math functions."""


def factorial(n):
    """Return n! (n must be a non-negative integer)."""
    if n < 0:
        return None  # factorial is not defined for negative numbers
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def is_prime(n):
    """Return True if n is a prime number, else False."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def reverse_number(n):
    """Return the digits of n reversed (e.g. 123 -> 321)."""
    sign = -1 if n < 0 else 1
    n = abs(n)
    rev = 0
    while n > 0:
        rev = rev * 10 + n % 10
        n //= 10
    return sign * rev


def is_palindrome(n):
    """Return True if n reads the same forwards and backwards."""
    return n >= 0 and n == reverse_number(n)
