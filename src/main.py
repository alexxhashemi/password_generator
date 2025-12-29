import random
import string
from abc import ABC, abstractmethod


class PasswordGenerator(ABC):
    @abstractmethod
    def generator(self):
        pass


class PinGenerator(PasswordGenerator):
    def __init__(self, lenght):
        self.lenght = lenght

    def generator(self):
        return ''.join([random.choice(string.digits) for _ in range(self.lenght)])


class RandomPasswordGenerator(PasswordGenerator):
    def __init__(self, lenght, numbers: bool = False, symbols: bool = False):
        self.lenght = lenght
        self.numbers = numbers
        self.symbols = symbols

    def generator(self):
        characters = (string.ascii_letters) + (string.punctuation) + (string.digits)
        return ''.join([random.choice(characters) for _ in range(16)])


if __name__ == '__main__':
    pin_generator = PinGenerator(lenght=8)
    print(pin_generator.generator())

    random_password_generator = RandomPasswordGenerator(lenght=16, numbers=True, symbols=True)
    print(random_password_generator.generator())
