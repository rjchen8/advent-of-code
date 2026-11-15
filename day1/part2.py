# AOC 2023 Day 1 Part 2

# Answer: 54980


def main():
    def get_num_from_word(s: str, i: int) -> int:
        word_to_num = {
            "one": 1,
            "two": 2,
            "three": 3,
            "four": 4,
            "five": 5,
            "six": 6,
            "seven": 7,
            "eight": 8,
            "nine": 9,
        }

        for w, n in word_to_num.items():
            # Not enough characters left
            if s.startswith(w, i):
                return n

        return -1

    result = 0

    # TODO: Make this a generator?
    with open(file="in.txt", mode="r", encoding="utf-8") as f:
        for line in f:
            f_d, l_d = "", ""
            i = 0

            while i < len(line):
                # If this char is numeric
                if line[i].isnumeric():
                    if f_d == "":
                        f_d = line[i]
                    l_d = line[i]

                # Is this char a start of a number?
                else:
                    n = get_num_from_word(line, i)

                    if n != -1:
                        if f_d == "":
                            f_d = str(n)
                        l_d = str(n)

                i += 1

            result += int(f_d + l_d)

    # TODO: Make this generic
    with open(file="out.txt", mode="w", encoding="utf-8") as f:
        f.write(str(result))


if __name__ == "__main__":
    main()
