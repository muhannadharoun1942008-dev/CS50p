
def main():
    greet = input("greetings: ")
    value(greet)
    print(f"${value(greet)}")

def value(greet):
    greet.split()
    greeting = greet[0].lower().strip(",")
    if greeting == "hello":
        return 0
    elif greeting.startswith("h"):
        return 20
    else:
        return 100

if __name__ == "__main__":
    main()
