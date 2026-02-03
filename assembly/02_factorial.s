// Example 2: Factorial (iterative)
// ARM64 Assembly for macOS (Apple Silicon)
// Function: int64_t factorial(int64_t n)

.global _factorial
.align 4

_factorial:
    mov x1, #1              // result = 1
    cmp x0, #1              // if n <= 1
    b.le done               // return 1

loop:
    mul x1, x1, x0          // result *= n
    sub x0, x0, #1          // n--
    cmp x0, #1              // while n > 1
    b.gt loop

done:
    mov x0, x1              // return result
    ret
