# LLMs as Non-Deterministic Compilers: Performance Analysis

## Executive Summary

This experiment demonstrates a key insight about LLMs as "compilers" for natural language: **if an LLM can translate human intent into any programming language, why not target the most performant option?**

Traditional compilers are deterministic—the same source always produces the same output. LLMs are non-deterministic—the same prompt may yield different implementations. But both share a fundamental purpose: translating higher-level specifications into executable code.

## The Experiment

We implemented 5 algorithms in both ARM64 Assembly and Python:

| # | Example | Complexity | Description |
|---|---------|------------|-------------|
| 1 | Sum two numbers | O(1) | Basic arithmetic |
| 2 | Factorial | O(n) | Loop with multiplication |
| 3 | Fibonacci | O(n) | Loop with state tracking |
| 4 | Array sum | O(n) | Memory traversal |
| 5 | Prime check | O(√n) | Division-heavy loop |

## Results

**Platform:** Apple Silicon M4, macOS, Python 3.x

| Example | Assembly (ns) | Python (ns) | Speedup |
|---------|---------------|-------------|---------|
| Sum two numbers | 247 | 64 | 0.3x |
| Factorial(12) | 168 | 276 | **1.6x** |
| Fibonacci(30) | 174 | 588 | **3.4x** |
| Array sum (1000 elements) | 511 | 13,171 | **25.8x** |
| is_prime(999983) | 467 | 21,527 | **46.1x** |

**Average speedup for non-trivial operations: ~19x**

## Analysis

### Why Sum Shows Python "Faster"

The simple addition case shows Python appearing faster (0.3x). This is misleading—the actual computation takes ~1 nanosecond in both cases. What we're measuring is:

- **Python:** Native bytecode dispatch for `a + b`
- **Assembly via ctypes:** FFI overhead (~200ns) + 1ns computation

For trivial operations, FFI overhead dominates. This is a measurement artifact, not a real-world consideration.

### Where Assembly Shines

As computational complexity increases, assembly's advantage becomes dramatic:

1. **Factorial (1.6x):** Moderate loop, multiplication
2. **Fibonacci (3.4x):** More iterations, multiple state variables
3. **Array sum (25.8x):** Memory access patterns, loop overhead
4. **Prime check (46.1x):** Division operations, complex control flow
