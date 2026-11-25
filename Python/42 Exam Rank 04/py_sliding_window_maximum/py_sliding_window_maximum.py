from collections import deque

def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    n = len(nums)

    # Casos no válidos
    if n == 0 or k <= 0 or k > n:
        return []

    dq = deque()   # guardará índices con valores decrecientes
    result = []

    for i, value in enumerate(nums):
        # Eliminar del final los valores menores o iguales al actual
        while dq and nums[dq[-1]] <= value:
            dq.pop()

        dq.append(i)

        # Eliminar del frente los índices que ya salieron de la ventana
        if dq[0] <= i - k:
            dq.popleft()

        # Cuando la ventana está completa, el máximo es el frente de la cola
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result

print(sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3))  # Expected: [3, 3, 5, 5, 6, 7]
print(sliding_window_maximum([1, 2, 3, 4, 5], 2))  # Expected: [2, 3, 4, 5]
print(sliding_window_maximum([5, 4, 3, 2, 1], 1))  # Expected: [5, 4, 3, 2, 1]
print(sliding_window_maximum([1, 2, 3], 3))  # Expected: [3]
print(sliding_window_maximum([1, 2, 3], 4))  # Expected: []
print(sliding_window_maximum([], 2))  # Expected: []
print(sliding_window_maximum([1, 2, 3], 0))  # Expected: []