# AOC 2023 Day 1 Part 1

# Answer: 55816


def main():
    """
    Straightforward. We get a .txt file with lines of text. For each line, we need
    to find the first and last digits, and then combine them (e.g. ab1c2 -> 12).

    The answer is the sum of the above for all lines in `in.txt`.
    Output the answer to a file called `out.txt`.
    """
    result = 0

    # TODO: Make this a generator?
    with open(file="in.txt", mode="r", encoding="utf-8") as f:
        for line in f:
            f_d, l_d = "", ""

            for char in line:
                if char.isnumeric():
                    if f_d == "":
                        f_d = char
                    l_d = char

            result += int(f_d + l_d)

    # TODO: Make this generic
    with open(file="out.txt", mode="w", encoding="utf-8") as f:
        f.write(str(result))


if __name__ == "__main__":
    main()
