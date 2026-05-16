import argparse
import csv
import sys


def parse_args():
    parser = argparse.ArgumentParser(
        description="Filter people.csv by gender, age, or name."
    )
    parser.add_argument(
        "--input", default="people.csv", metavar="FILE",
        help="Source CSV file (default: people.csv)"
    )
    parser.add_argument(
        "--output", metavar="FILE",
        help="Write results to FILE instead of stdout"
    )
    parser.add_argument(
        "--gender", choices=["Male", "Female"],
        help="Filter by gender"
    )
    parser.add_argument(
        "--min-age", type=int, metavar="N",
        help="Include only rows where Age >= N"
    )
    parser.add_argument(
        "--max-age", type=int, metavar="N",
        help="Include only rows where Age <= N"
    )
    parser.add_argument(
        "--name", metavar="TEXT",
        help="Include only rows where Name contains TEXT (case-insensitive)"
    )
    return parser.parse_args()


def matches(row, args):
    if args.gender and row["Gender"] != args.gender:
        return False
    age = int(row["Age"])
    if args.min_age is not None and age < args.min_age:
        return False
    if args.max_age is not None and age > args.max_age:
        return False
    if args.name and args.name.lower() not in row["Name"].lower():
        return False
    return True


def main():
    args = parse_args()

    with open(args.input, newline="") as infile:
        reader = csv.DictReader(infile)
        rows = [row for row in reader if matches(row, args)]
        fieldnames = reader.fieldnames

    if args.output:
        with open(args.output, "w", newline="") as outfile:
            writer = csv.DictWriter(outfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        print(f"{len(rows)} rows written to {args.output}.")
    else:
        writer = csv.DictWriter(sys.stdout, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
        print(f"\n{len(rows)} rows matched.", file=sys.stderr)


if __name__ == "__main__":
    main()
