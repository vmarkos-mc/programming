from materials import foo
from matplotlib import pyplot as plt
from timeit import timeit

# First implementation, using sorted
def max_three(ns):
    if len(ns) < 3:
        raise ValueError(f'Expected at least 3 elements, got {ns}.')
    return tuple(sorted(ns)[-3:])


# Avoiding sorted
def max_three_better(ns):
    if len(ns) < 3:
        raise ValueError(f'Expected at least 3 elements, got {ns}.')
    max_3 = ns[:3]
    for x in ns[3:]:
        min_3 = min(max_3)
        if x > min_3:
            max_3.remove(min_3)
            max_3.append(x)
    return tuple(max_3)


def benchmark():
    ns = list(range(3, 101))
    nns = [foo(n) for n in ns]
    mts = [timeit(lambda : max_three(ns), number=100) for ns in nns]
    mtbs = [timeit(lambda : max_three_better(ns), number=100) for ns in nns]
    plt.plot(ns, mts)
    plt.plot(ns, mtbs)
    plt.show()



if __name__ == '__main__':
    benchmark()
    # ns = foo()
    # print(ns)
    # print(max_three(ns))
    # print(max_three_better(ns))