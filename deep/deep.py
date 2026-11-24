def think_deep():
    answer = input("what is the anwser to the great question of life, the universe, and everything? ")
    a = answer.lower().strip()
    det(a)


def det(a):
    if a == "42" or a == "forty two" or a == "forty-two":
        print("Yes")
    else:
        print("No")


think_deep()
