import emoji

def main():
    t = input("input: ")
    t = emoji.emojize(t, language='alias')
    print("output:", t)

main()
