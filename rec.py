# Recursion
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)

print(factorial(5))

# Recursive method
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(0), fibonacci(1), fibonacci(2), fibonacci(3), fibonacci(4), fibonacci(5), fibonacci(6), fibonacci(7))

# Dynamic method
def fib2(n):
    if n <= 1:
        return n
    first = result = 0
    second = 1
    for i in range(n-1):
        result = first + second
        first = second
        second = result
    return result
print(fib2(0), fib2(1), fib2(2), fib2(3), fib2(4), fib2(5), fib2(6), fib2(7))