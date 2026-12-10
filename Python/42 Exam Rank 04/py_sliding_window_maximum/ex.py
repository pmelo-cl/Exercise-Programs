def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
	if k == 0 or k > len(nums) or not nums:
		return []

	result = []

	for i in range(len(nums) - k + 1):
		maximo = nums[i]
		for j in range(i +1, i + k):
			if maximo < nums[j]:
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
