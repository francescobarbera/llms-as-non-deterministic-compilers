// Example 5: Check if number is prime
// ARM64 Assembly for macOS (Apple Silicon)
// Function: int64_t is_prime(int64_t n)
// Returns: 1 if prime, 0 if not

.global _is_prime
.align 4

_is_prime:
    cmp x0, #2              // if n < 2
    b.lt not_prime          // not prime
    b.eq is_prime_yes       // 2 is prime

    // Check if even
    tst x0, #1              // test lowest bit
    b.eq not_prime          // if even, not prime

    // Check odd divisors from 3 to sqrt(n)
    mov x1, #3              // divisor = 3
    mov x4, x0              // save n

check_loop:
    // Check if divisor * divisor > n
    mul x2, x1, x1          // x2 = divisor^2
    cmp x2, x4              // if divisor^2 > n
    b.gt is_prime_yes       // it's prime

    // Check if n % divisor == 0
    udiv x2, x4, x1         // x2 = n / divisor
    msub x3, x2, x1, x4     // x3 = n - (n/divisor)*divisor = n % divisor
    cbz x3, not_prime       // if remainder == 0, not prime

    add x1, x1, #2          // divisor += 2 (skip evens)
    b check_loop

is_prime_yes:
    mov x0, #1
    ret

not_prime:
    mov x0, #0
    ret
