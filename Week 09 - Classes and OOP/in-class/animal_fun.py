from Animals import Animal, Cat, Dog

if __name__ == '__main__':
    a = Animal('Alice')
    b = Dog('Bobby')
    c = Cat('Clara')
    animals = [a, b, c]
    for x in animals:
        x.run()
        print(f'{x.name}: {x}')