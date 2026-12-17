# Various ways to compute fibonacci numbers
# Reminder: f(0) == f(1) == 1, f(n) == f(n-1) + f(n-2)

from timeit import timeit
from matplotlib import pyplot as plt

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


def fib_tco(n):
    if n < 2:
        return 1
    def helper(previous=1, current=1, i=0):
        if i == n - 1:
            return current
        return helper(previous=current, current=previous + current, i=i + 1)
    return helper()


def plot_results():
    ns = list(range(100))
    fibs = [timeit(lambda : fib(n), number=1000) for n in ns]
    tcos = [timeit(lambda : fib_tco(n), number=1000) for n in ns]
    plt.plot(ns, fibs)
    plt.plot(ns, tcos)
    plt.show()


if __name__ == '__main__':
    fns = [fib, fib_tco]
    for f in fns:
        print(', '.join(str(f(n)) for n in range(10)))
    # res_f = timeit(lambda : fib(100), number=10000)
    # res_t = timeit(lambda : fib_tco(100), number=10000)
    # print(res_f)
    # print(res_t)
    plot_results()