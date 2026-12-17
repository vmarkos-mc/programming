def foo(n):
    if n == 0:
        return True
    # if n == 1:
    #     return False
    return not foo(n - 1)

if __name__ == '__main__':
    print({x: foo(x) for x in range(10)})