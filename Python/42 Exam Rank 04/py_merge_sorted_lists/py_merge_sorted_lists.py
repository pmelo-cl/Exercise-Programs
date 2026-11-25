#sin sorted
def _sift_down(heap: list[tuple[int, int, int]], i: int) -> None:
    n = len(heap)
    while True:
        left = 2 * i + 1
        right = 2 * i + 2
        smallest = i

        if left < n and heap[left][0] < heap[smallest][0]:
            smallest = left
        if right < n and heap[right][0] < heap[smallest][0]:
            smallest = right

        if smallest == i:
            break

        heap[i], heap[smallest] = heap[smallest], heap[i]
        i = smallest


def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    non_empty = [lst for lst in lists if lst]
    if not non_empty:
        return []

    heap: list[tuple[int, int, int]] = []
    for li, lst in enumerate(non_empty):
        heap.append((lst[0], li, 0))

    for i in range(len(heap) // 2 - 1, -1, -1):
        _sift_down(heap, i)

    result: list[int] = []

    while heap:
        value, li, ei = heap[0]
        result.append(value)

        ei += 1
        if ei < len(non_empty[li]):
            heap[0] = (non_empty[li][ei], li, ei)
        else:
            heap[0] = heap[-1]
            heap.pop()

        if heap:
            _sift_down(heap, 0)

    return result

#con sorted
def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    return sorted(x for sub in lists for x in sub)


print(merge_sorted_lists([[1, 3, 5], [2, 4, 6]]))  # Expected: [1, 2, 3, 4, 5, 6]
print(merge_sorted_lists([[1, 5, 9], [2, 3, 8], [4, 6, 7]]))  # Expected: [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(merge_sorted_lists([[5], [1, 3], [2, 4]]))  # Expected: [1, 2, 3, 4, 5]
print(merge_sorted_lists([[1, 1, 2], [2, 3, 3]]))  # Expected: [1, 1, 2, 2, 3, 3]
print(merge_sorted_lists([[], [1, 2, 3]]))  # Expected: [1, 2, 3]
print(merge_sorted_lists([[]]))  # Expected: []
print(merge_sorted_lists([[-5, -1, 0], [-3, 2, 4]]))  # Expected: [-5, -3, -1, 0, 2, 4]
print(merge_sorted_lists([[10], [10], [10]]))  # Expected: [10, 10, 10]