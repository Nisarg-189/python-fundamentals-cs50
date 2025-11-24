import sys
import random
from pyfiglet import Figlet

def main():
    figlet = Figlet()
    fonts = figlet.getFonts()

    # command line argument:
    if len(sys.argv) == 1:
        font = random.choice(fonts)     # incase, no font specified

    elif len(sys.argv) == 3 and sys.argv[1] in ["-f" , "-- font"]:
        font = sys.argv[2]               # font given by user

        if font not in fonts:
            print("Invalid font name: ") # if font doesn't match

    else:
        sys.exit("Invlid usage")         # exit code

    figlet.setFont(font = font)          # font set

    text = input("Input: " )             # input from user

    print(figlet.renderText(text))       # printing

if __name__ == "__main__":
    main()


