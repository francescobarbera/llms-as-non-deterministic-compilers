"""
Python implementations of the 5 examples
For comparison with ARM64 assembly
"""


def sum_two(a: int, b: int) -> int:
    """Example 1: Sum two numbers"""
    return a + b


def factorial(n: int) -> int:
    """Example 2: Factorial (iterative)"""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def fibonacci(n: int) -> int:
    """Example 3: Fibonacci (nth number, iterative)"""
    if n == 0:
        return 0
    if n == 1:
        return 1

    a, b = 0, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b


def array_sum(arr: list[int]) -> int:
    """Example 4: Sum array of integers"""
    total = 0
    for x in arr:
        total += x
    return total


def is_prime(n: int) -> bool:
    """Example 5: Check if number is prime"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True
