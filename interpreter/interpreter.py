def calc():

    x, y, z = input(" ").split(" ")

    x, z = float(x), float(z)

    if y == "+":
        r = x + z
    elif y == "-":
        r = x - z
    elif y == "*":
        r = x * z
    elif y == "/":
        r = x / z
    else: print("unrecognized input")

    print(f"{r:.1f}")

calc()
