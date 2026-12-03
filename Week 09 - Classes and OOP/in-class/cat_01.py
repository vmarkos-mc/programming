def meow():
    print('Meow!')

def walk(x):
    x += 1
    print_cat(x)
    return x

def run(x):
    x += 3
    print_cat(x)
    return x

def print_cat(x):
    ground = '_' * 10
    ground = ground[:x] + '*' + ground[(x+1):]
    print(ground)

if __name__ == '__main__':
    x = 0
    print_cat(x)
    while True:
        action = input('Enter cat action: ')
        if action == 'walk':
            x = walk(x)
        elif action == 'run':
            x = run(x)
        elif action == 'meow':
            meow()
        else:
            print('Invalid action!')