def bark():
    print('Woof!')

def walk(x):
    x += 1
    print_dog(x)
    return x

def run(x):
    x += 3
    print_dog(x)
    return x

def print_dog(x):
    ground = '_' * 10
    ground = ground[:x] + '*' + ground[(x+1):]
    print(ground)

if __name__ == '__main__':
    x = 0
    print_dog(x)
    while True:
        action = input('Enter dog action: ')
        if action == 'walk':
            x = walk(x)
        elif action == 'run':
            x = run(x)
        elif action == 'bark':
            bark()
        else:
            print('Invalid action!')