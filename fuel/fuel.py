def main():
    while True:
        try:
            var = input("fraction: ")
            x, y = map(int, var.split("/"))
            result = calc(x, y)
        except (ValueError, ZeroDivisionError):
            pass
        else:
            print(result)
            break

def calc(x, y):
    if x <= y and x >= 0:
        p = (x / y) * 100
        if p <= 1:
            return "E"
        elif p >= 99:
            return "F"
        else:
            return f"{round(p)}%"
    else:
        raise ValueError


main()
