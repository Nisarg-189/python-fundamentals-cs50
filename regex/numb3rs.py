import sys
import csv

def main():

    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-linearhuments")

    in_file = sys.argv[1]
    out_file = sys.argv[2]

#Open and read in_file(input-file)
    try:
        with open(in_file, "r") as file1:
            reader = csv.DictReader(file1)

            students = []
            for row in reader:
                last, first = row["name"].split(", ")
                house = row["house"]
                students.append({"first": first, "last": last, "house": house})

    except FileNotFoundError:
        sys.exit(f"Could Not Read: {in_file}")


# For Output with clean data
    with open(out_file, "w") as file2:
        writer = csv.DictWriter(file2, fieldnames = ["first", "last", "house"])
        writer.writeheader()
        for student in students:
            writer.writerow(student)

if __name__ == "__main__":
    main()