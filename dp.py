def fib(n):
    if n == 0 :
        return 0
    elif n == 1:
        return 1

    if lookup[n] is not None:
        return lookup[n]

    lookup[n] = fib(n-1) + fib(n-2)
    return lookup[n]

lookup = [None]*1000
print(fib(900))
print(lookup)