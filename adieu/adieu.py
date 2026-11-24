import inflect
p = inflect.engine()

def main():
    names = []
    while True:
        try:
            name = input("name: ")
            names.append(name)
        except EOFError:
            break
    print()
    print("Adieu, adieu, to", p.join(names))

main()
