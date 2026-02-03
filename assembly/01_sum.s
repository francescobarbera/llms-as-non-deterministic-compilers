// Example 1: Sum two numbers
// ARM64 Assembly for macOS (Apple Silicon)
// Function: int64_t sum(int64_t a, int64_t b)

.global _sum
.align 4

_sum:
    add x0, x0, x1      // x0 = x0 + x1 (result in x0)
    ret                  // return
