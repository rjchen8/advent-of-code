def solve(input: list[str]) -> int:
    # roygbv
    # % 6 = 0 -> r
    # % 6 = 1 -> o
    # ...

    # Distance of each colour from next red
    distances = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    current = "r"

    instructions = input[0]
    distance = 0

    for i in instructions:
        if i == current:
            distance += 6
        # "Loop around". Go to next r, then whatever distance i is from r
        elif distances[i] < distances[current]:
            distance += (6 - distances[current]) + distances[i]
        # Just go right.
        else:
            distance += distances[i] - distances[current]

        current = i

    return distance
