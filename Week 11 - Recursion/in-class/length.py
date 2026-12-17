# Assume that we cannot use len() for this file

def length(xs):
    pass


if __name__ == '__main__':
    # Using len() below just for testing:
    TESTS = [
        list(range(10)),
        [1, 2, 3, 4],
        {3, 0, 1, 7, 9, 11},
    ]
    fns = [length]
    for f in fns:
        tests_passed = all(length(t) == len(t) for t in TESTS)
        print(f'Function "{f.__name__}()" passed all tests? {tests_passed}')