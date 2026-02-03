#!/usr/bin/env python3
"""
Benchmark: ARM64 Assembly vs Python
Demonstrates that LLMs can "compile" to any target language,
including assembly for maximum performance.
"""

import ctypes
import time
import statistics
from pathlib import Path

# Add python module path
import sys
sys.path.insert(0, str(Path(__file__).parent / "python"))

from functions import sum_two, factorial, fibonacci, array_sum, is_prime


# Load the assembly shared library
lib_path = Path(__file__).parent / "libexamples.dylib"
if not lib_path.exists():
    print("ERROR: libexamples.dylib not found. Run ./build.sh first")
    sys.exit(1)

asm_lib = ctypes.CDLL(str(lib_path))

# Define function signatures
asm_lib.sum.argtypes = [ctypes.c_int64, ctypes.c_int64]
asm_lib.sum.restype = ctypes.c_int64

asm_lib.factorial.argtypes = [ctypes.c_int64]
asm_lib.factorial.restype = ctypes.c_int64

asm_lib.fibonacci.argtypes = [ctypes.c_int64]
asm_lib.fibonacci.restype = ctypes.c_int64

asm_lib.array_sum.argtypes = [ctypes.POINTER(ctypes.c_int64), ctypes.c_int64]
asm_lib.array_sum.restype = ctypes.c_int64

asm_lib.is_prime.argtypes = [ctypes.c_int64]
asm_lib.is_prime.restype = ctypes.c_int64


def benchmark(name: str, asm_func, py_func, iterations: int = 100000):
    """Run benchmark comparing assembly vs Python"""

    # Warmup
    for _ in range(1000):
        asm_func()
        py_func()

    # Benchmark assembly
    asm_times = []
    for _ in range(10):
        start = time.perf_counter_ns()
        for _ in range(iterations):
            asm_func()
        elapsed = time.perf_counter_ns() - start
        asm_times.append(elapsed / iterations)

    # Benchmark Python
    py_times = []
    for _ in range(10):
        start = time.perf_counter_ns()
        for _ in range(iterations):
            py_func()
        elapsed = time.perf_counter_ns() - start
        py_times.append(elapsed / iterations)

    asm_avg = statistics.mean(asm_times)
    py_avg = statistics.mean(py_times)
    speedup = py_avg / asm_avg

    return {
        "name": name,
        "asm_ns": asm_avg,
        "py_ns": py_avg,
        "speedup": speedup,
    }


def main():
    print("=" * 70)
    print("LLMs as Non-Deterministic Compilers: Performance Benchmark")
    print("ARM64 Assembly vs Python on Apple Silicon (M4)")
    print("=" * 70)
    print()

    results = []

    # Example 1: Sum two numbers
    print("Running: Example 1 - Sum two numbers (a=42, b=58)")
    result = benchmark(
        "Sum two numbers",
        lambda: asm_lib.sum(42, 58),
        lambda: sum_two(42, 58),
    )
    # Verify correctness
    assert asm_lib.sum(42, 58) == sum_two(42, 58) == 100
    results.append(result)

    # Example 2: Factorial
    print("Running: Example 2 - Factorial(12)")
    result = benchmark(
        "Factorial(12)",
        lambda: asm_lib.factorial(12),
        lambda: factorial(12),
    )
    assert asm_lib.factorial(12) == factorial(12) == 479001600
    results.append(result)

    # Example 3: Fibonacci
    print("Running: Example 3 - Fibonacci(30)")
    result = benchmark(
        "Fibonacci(30)",
        lambda: asm_lib.fibonacci(30),
        lambda: fibonacci(30),
    )
    assert asm_lib.fibonacci(30) == fibonacci(30) == 832040
    results.append(result)

    # Example 4: Array sum
    print("Running: Example 4 - Sum array of 1000 integers")
    py_arr = list(range(1, 1001))
    c_arr = (ctypes.c_int64 * 1000)(*py_arr)
    result = benchmark(
        "Array sum (1000 elements)",
        lambda: asm_lib.array_sum(c_arr, 1000),
        lambda: array_sum(py_arr),
        iterations=10000,
    )
    assert asm_lib.array_sum(c_arr, 1000) == array_sum(py_arr) == 500500
    results.append(result)

    # Example 5: Prime check
    print("Running: Example 5 - is_prime(999983)")
    result = benchmark(
        "is_prime(999983)",
        lambda: asm_lib.is_prime(999983),
        lambda: is_prime(999983),
    )
    assert asm_lib.is_prime(999983) == 1
    assert is_prime(999983) is True
    results.append(result)

    # Print results
    print()
    print("=" * 70)
    print("RESULTS")
    print("=" * 70)
    print()
    print(f"{'Example':<30} {'ASM (ns)':<12} {'Python (ns)':<12} {'Speedup':<10}")
    print("-" * 70)

    for r in results:
        print(f"{r['name']:<30} {r['asm_ns']:<12.1f} {r['py_ns']:<12.1f} {r['speedup']:<10.1f}x")

    print("-" * 70)
    avg_speedup = statistics.mean(r["speedup"] for r in results)
    print(f"{'Average speedup:':<54} {avg_speedup:.1f}x")
    print()

    return results


if __name__ == "__main__":
    main()
