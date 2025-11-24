def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    #Rule 1 - First two characters to be alphabets
    if len(s) < 2 or not s[:2].isalpha():
        return False
    #Rule 2 - Length b/w 2 and 6
    if 2 > len(s) or len(s)> 6:
        return False
    #Rule 3 - No periods, space and pubctuations
    if not s.isalnum():
        return False
    #Rule 4 - Numbers should come at the end of plate
    for i, char in enumerate(s):
        if char.isdigit():
            # 0 can't be first char
            if char == "0":
                return False
            # Everything after this must be numbers
            if not s[i:].isdigit():
                return False
            break
        
    return True

if __name__ == '__main__':
    main()
    