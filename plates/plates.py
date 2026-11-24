def main():
        plate = input("plate: ")
        if is_valid(plate):
            print("valid")
        else:
            print("invalid")

def is_valid(s):
    return start(s) and  length(s) and s.isalnum() and numb(s)

def start(s):
    return s[:2].isalpha()

def length(s):
    return 2 <= len(s) <= 6

def numb(s):
    for d in range(len(s)):
        if s[d].isdigit():
            return s[d:].isdigit() and s[d] != "0"
    return True

main()
