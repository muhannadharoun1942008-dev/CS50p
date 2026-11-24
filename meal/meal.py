def main():
    time = input("what time is it? ")
    t = convert(time)
    det(t)

def convert(time):
    hour, minute = time.split(":")
    return int(hour) + int(minute)/60

def det(k):
    if 7<=k<=8:
        print("breakfast time")
    elif 12<=k<=13:
        print("lunch time")
    elif 18<=k<=19:
        print("dinner time")
    else:
        print("")

if __name__ == "__main__":
    main()
