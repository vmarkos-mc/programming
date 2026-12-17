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


if __name__ == '__main__':
    fns = [fib]
    for f in fns:
        print(', '.join(str(f(n)) for n in range(10)))