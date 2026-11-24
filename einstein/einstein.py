c = 3*10**8
def calc_energy():
    m = int(input("m:"))
    e = calc(m)
    print("e=",e)

def calc(n):
    return n * c**2

calc_energy()
