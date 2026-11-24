due = 50
while due > 0 :
    print(f"amount due: {due}")
    x = int(input("insert coin: "))
    if x in {25, 10, 5}:
        due -= x

print(f"change owed: {-due}")
