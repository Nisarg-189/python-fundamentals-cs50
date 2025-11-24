def main():
    while True:
        try:
            #  input
            fraction = input("Fraction: ")
            x, y = fraction.split("/")

            # Convert to integers
            x = int(x)
            y = int(y)

            # Check for zero denominator and x > y
            if y == 0 or x > y or x <0 or y <0:
                raise ValueError

            # Calculate percentage
            perc = round((x / y) * 100)

            # Output result based on rules
            if perc <= 1:
                print("E")
            elif perc >= 99:
                print("F")
            else:
                print(f"{perc}%")
            break

        except (ValueError, ZeroDivisionError):
            # Reprompt on any invalid input
            continue


if __name__ == "__main__":
    main()