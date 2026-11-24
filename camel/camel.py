camel = input("camelCase: ")
s = ""

for c in camel:

    if c.isupper():
        s += "_" + c.lower()

    else:
        s += c
print(f"snake_case: {s}")
