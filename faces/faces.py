def main():
    e = input("")
    print(convert(e))

def convert(text):
    return text.replace(":)","🙂").replace(":(","🙁")
main()
