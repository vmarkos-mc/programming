# cat_fun.py

from Cat import Cat

if __name__ == '__main__':
    name = input('Enter cat name: ')
    cat = Cat(name)
    while True:
        action = input('Enter a cat action: ').lower()
        if action == 'meow':
            cat.meow()
        elif action == 'walk':
            cat.walk()
        elif action == 'run':
            cat.run()
        else:
            print('Invalid action!')
        print(cat)