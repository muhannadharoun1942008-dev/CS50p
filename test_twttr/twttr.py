def main():
    string = input("word: ")
    shorten(string)
    print(shorten(string))

def shorten(string):
    stripped = ""
    for l in string:
        if l.lower() in ("a", "e", "o", "i", "U"):
            continue
        stripped += l
    return stripped

if __name__ == "__main__":
    main()
