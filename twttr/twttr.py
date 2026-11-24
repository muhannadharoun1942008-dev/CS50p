vowels = {"a", "o", "u", "i", "e"}
def main():
    word = input("input: ")
    print(shorten(word))

def shorten(word):
    output = ""
    for v in word:
        if v.lower() in vowels:
            continue
        output += v
    return output

if __name__ == "__main__":
    main()
