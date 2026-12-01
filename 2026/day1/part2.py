from heapq import heappop, heappush


def solve(input: list[str]) -> int:
    # ID on each line of input
    # Find top 3 least common IDs, return their product

    freq = {}

    for id in input:
        if id not in freq:
            freq[id] = 1
        else:
            freq[id] += 1

    # Max heap. Push (-count, id), and pop once the size is > 3 to kick the largest count out.
    top_3 = []
    for id, count in freq.items():
        heappush(top_3, (-count, id))

        if len(top_3) > 3:
            heappop(top_3)

    result = 1
    for count, id in top_3:
        result *= int(id)

    return result
