import random
import sys
from pyfiglet import Figlet

figlet = Figlet()

def main():
    sys.argv

    if len(sys.argv) == 1:
        figlet.setFont(font=random.choice(figlet.getFonts()))

    elif len(sys.argv) == 3 and (sys.argv[1] == "-f" or sys.argv[1] == "--font"):
        figlet.setFont(font=sys.argv[2])

    else:
        sys.exit("invalid usage")



    s = input("Input: ")
    print("Output:" + "\n")
    print(figlet.renderText(s))

main()
