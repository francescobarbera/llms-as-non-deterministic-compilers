# LLMs as Non-Deterministic Compilers

A research project exploring Large Language Models as "compilers" that translate natural language intent directly into multiple programming languages, including ARM64 assembly.

## Core Concept

Traditional compilers are deterministic: the same source code always produces the same output. LLMs offer a different paradigm—a non-deterministic compiler where:

- **Input:** Natural language intent (e.g., "calculate the nth Fibonacci number efficiently")
- **Output:** Working code in any target language (Python, C, ARM64 assembly, etc.)

The key insight: developers can specify what they want and request the output in any language without being experts in that language.

## Project Structure

```
.
├── assembly/           # ARM64 assembly implementations
│   ├── 01_sum.s       # Add two numbers
│   ├── 02_factorial.s # Iterative factorial
│   ├── 03_fibonacci.s # Fibonacci sequence
│   ├── 04_array_sum.s # Sum array of integers
│   └── 05_prime_check.s # Primality test
├── python/
│   └── functions.py   # Python implementations of the same algorithms
├── benchmark.py       # Performance comparison harness
├── build.sh           # Build script for ARM64 assembly
├── REPORT.md          # Detailed analysis and findings
└── libexamples.dylib  # Compiled shared library (macOS)
```

## Usage

Build the assembly into a shared library:

```bash
./build.sh
```

Run the benchmark:

```bash
python3 benchmark.py
```
