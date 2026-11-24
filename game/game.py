import random

def main():
    while True:
        try:
            n = int(input("level: "))
            if n <= 0:
                print("choose a positive integer.")
            else:
                break
        except ValueError:
            pass
    a = random.randint(1, n)
    while True:
        try:
            g = int(input("guess: "))
            if g <= 0:
                continue
            elif g < a:
                print("Too small!")
            elif g > a:
                print("Too large!")
            else:
                break
        except ValueError:
            pass
    print("Just right!")
main()
