# dog_fun.py

from Dog import Dog

if __name__ == '__main__':
    name = input('Enter dog name: ')
    dog = Dog(name)
    while True:
        action = input('Enter a dog action: ').lower()
        if action == 'bark':
            dog.bark()
        elif action == 'walk':
            dog.walk()
        elif action == 'run':
            dog.run()
        else:
            print('Invalid action!')
        print(dog)