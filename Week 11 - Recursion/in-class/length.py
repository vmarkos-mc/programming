# Assume that we cannot use len() for this file

def length(xs):
    count = 0
    for _ in xs:
        count += 1
    return count


def length_rec(xs):
    if xs == []:
        return 0
    return 1 + length_rec(xs[1:])


if __name__ == '__main__':
    # Using len() below just for testing:
    TESTS = [
        [],
        list(range(10)),
        [1, 2, 3, 4],
        [-2, 9, 0, 'a', 'b', 1.05]
    ]
    fns = [length, length_rec]
    for f in fns:
        tests_passed = all(f(t) == len(t) for t in TESTS)
        print(f'Function "{f.__name__}()" passed all tests? {tests_passed}')