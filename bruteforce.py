def fib(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    result = preprev = 0
    prev = 1
    for i in range(n-1):
        result = prev + preprev
        preprev = prev
        prev = result
    return result

print(fib(8))
