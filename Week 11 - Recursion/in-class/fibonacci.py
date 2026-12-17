# Various ways to compute fibonacci numbers
# Reminder: f(0) == f(1) == 1, f(n) == f(n-1) + f(n-2)

def fib(n):
    if n < 2:
        return 1
    previous = 1
    current = 1
    for _ in range(n - 1):
        temp = current
        current = previous + current
        previous = temp
    return current


def fib_rec(n):
    if n < 2:
        return 1
    return fib_rec(n - 1) + fib_rec(n - 2)


if __name__ == '__main__':
    fns = [fib, fib_rec]
    for f in fns:
        print(', '.join(str(f(n)) for n in range(50)))