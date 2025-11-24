import sys

def main():

    if len(sys.argv) < 2:
        print("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")


#File Name
    f_name = sys.argv[1]

# Checking Extension
    if not f_name.endswith(".py"):
        sys.exit("Not a Python file")

# Open File
    try:
        with open(f_name, "r") as file:
            reader = file.readlines()
    except FileNotFoundError:
        sys.exit("File does not exist")

#Counting lines (except blank and comments)
    code_lines = 0
    for line in reader:
        stripped = line.lstrip()

        if stripped == "" or stripped == "\n":
            continue
        if stripped.startswith("#"):
            continue

        code_lines += 1

    print(code_lines)

if __name__ == "__main__":
    main()





