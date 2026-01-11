import heapq
import random


def create_sorted_nested_list(rows_count, min_len, max_len, min_val, max_val):

    big_list = []

    for _ in range(rows_count):
        current_length = random.randint(min_len, max_len)

        sublist = [random.randint(min_val, max_val) for _ in range(current_length)]

        sublist.sort()

        big_list.append(sublist)

    return big_list


def merge_k_lists(lists):
    heap = []
    merged_list = []

    for list in lists:
        heapq.heappush(heap, list)

    while heap:
        min = heapq.heappop(heap)
        merged_list.append(min[0])
        if len(min) > 1:
            heapq.heappush(heap, min[1:])

    return merged_list


if __name__ == "__main__":
    # lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    lists = create_sorted_nested_list(
        rows_count=10,
        min_len=3,
        max_len=8,
        min_val=1,
        max_val=100
    )
    merged_list = merge_k_lists(lists)

    print(f"\tGenerated list \n{lists}")
    print("---" * 35)
    print(f"\tMerged list \n{merged_list}")
