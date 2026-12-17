# Sample factorial implementations

def factorial(n):
    if n == 0:
        return 1
    p = 1
    for i in range(1, n + 1):
        p *= i
    return p


def factorial_rec(n):
    if n == 0:
        return 1
    return n * factorial_rec(n - 1)


def factorial_tco(n):
    # Base case, outside helper
    if n == 0:
        return 1
    def helper(n, p, i):
        # helper takes as argument all original arguments of factorial
        # plus any helper variables, e.g., i, p, in this case.
        if i == n + 1:
            # Once we reach the end of the computation, we return p.
            return p
        # In each recursive, we update helper arguments respectively.
        return helper(n, p * i, i + 1)
    return helper(n, p = 1, i = 1)


if __name__ == '__main__':
    for f in [factorial, factorial_rec, factorial_tco]:
        print(', '.join(str(f(i)) for i in range(11)))