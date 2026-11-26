from collections import deque

def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    n = len(nums)

    if n == 0 or k <= 0 or k > n:
        return []

    dq = deque()
    result = []

    for i, value in enumerate(nums):
        while dq and nums[dq[-1]] <= value:
            dq.pop()

        dq.append(i)

        if dq[0] <= i - k:
            dq.popleft()

        if i >= k - 1:
            result.append(nums[dq[0]])

    return result

def sliding_window_maximum_naive(nums, k):
    if not nums or k <= 0 or k > len(nums):
        return []
    result = []
    for i in range(len(nums) - k + 1):
        maximo = nums[i]
        for j in range(i + 1, i + k):
            if nums[j] > maximo:
                maximo = nums[j]
        result.append(maximo)
    return result


print(sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3))  # Expected: [3, 3, 5, 5, 6, 7]
print(sliding_window_maximum([1, 2, 3, 4, 5], 2))  # Expected: [2, 3, 4, 5]
print(sliding_window_maximum([5, 4, 3, 2, 1], 1))  # Expected: [5, 4, 3, 2, 1]
print(sliding_window_maximum([1, 2, 3], 3))  # Expected: [3]
print(sliding_window_maximum([1, 2, 3], 4))  # Expected: []
print(sliding_window_maximum([], 2))  # Expected: []
print(sliding_window_maximum([1, 2, 3], 0))  # Expected: []