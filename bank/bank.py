
def test():
    import string
    greet = input("greetings: ").split()
    a = greet[0].lower().strip(string.punctuation)

    det(a)

def det(a):
    if a == "hello":
        print("$0")
    elif a.startswith("h"):
        print("$20")
    else:
        print("$100")

test()
