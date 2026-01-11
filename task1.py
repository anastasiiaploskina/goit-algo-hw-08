import heapq


def min_cost_to_connect_cables(cable_lengths):
    if not cable_lengths:
        return 0

    heapq.heapify(cable_lengths)
    total_cost = 0

    while len(cable_lengths) > 1:
        first = heapq.heappop(cable_lengths)
        second = heapq.heappop(cable_lengths)
        cost = first + second
        total_cost += cost
        heapq.heappush(cable_lengths, cost)

    return total_cost


if __name__ == "__main__":
    try:
        cables = [4, 3, 2, 6]
        assert min_cost_to_connect_cables(cables) == 29

        cables = [1, 2, 3, 4]
        assert min_cost_to_connect_cables(cables) == 19

        cables = [7, 5, 4, 9]
        assert min_cost_to_connect_cables(cables) == 50

    except AssertionError:
        print("Assertion failed!")

    else:
        print("Assertion completed!")
