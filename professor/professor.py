import random

def main():
    level = get_level()
    points = 0
    for _ in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        answer = x + y
        for _ in range(3):
            try:
                guess = int(input(f"{x} + {y} = "))
            except ValueError:
                print("EEE")
                continue
            if guess == answer:
                points += 1
                break
            print("EEE")
        else:
            print(f"{x} + {y} = {answer}")
    print("Score:", points)

def get_level():
    while True:
        try:
            n = int(input("Level: "))
            if n in (1, 2, 3):
                return n
        except ValueError:
            pass

def generate_integer(level):
    while True:
        try:
            if level == 1:
                return random.randint(0, 9)
            elif level == 2:
                return random.randint(10, 99)
            elif level == 3:
                return random.randint(100, 999)
            else:
                raise ValueError
        except ValueError:
            pass

if __name__ == "__main__":
    main()
