// Example 4: Sum array of integers
// ARM64 Assembly for macOS (Apple Silicon)
// Function: int64_t array_sum(int64_t* arr, int64_t length)

.global _array_sum
.align 4

_array_sum:
    mov x2, #0              // sum = 0
    cbz x1, done            // if length == 0, return 0

sum_loop:
    ldr x3, [x0], #8        // load *arr into x3, arr += 8
    add x2, x2, x3          // sum += *arr
    sub x1, x1, #1          // length--
    cbnz x1, sum_loop       // while length != 0

done:
    mov x0, x2              // return sum
    ret
