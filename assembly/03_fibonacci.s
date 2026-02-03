// Example 3: Fibonacci (nth number, iterative)
// ARM64 Assembly for macOS (Apple Silicon)
// Function: int64_t fibonacci(int64_t n)

.global _fibonacci
.align 4

_fibonacci:
    cmp x0, #0              // if n == 0
    b.eq return_zero
    cmp x0, #1              // if n == 1
    b.eq return_one

    mov x1, #0              // a = 0
    mov x2, #1              // b = 1
    sub x0, x0, #1          // counter = n - 1

fib_loop:
    add x3, x1, x2          // temp = a + b
    mov x1, x2              // a = b
    mov x2, x3              // b = temp
    sub x0, x0, #1          // counter--
    cbnz x0, fib_loop       // while counter != 0

    mov x0, x2              // return b
    ret

return_zero:
    mov x0, #0
    ret

return_one:
    mov x0, #1
    ret
