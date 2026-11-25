def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:
    if dim <= 0:
        return []

    valid_stars =
    {
        (row, col)
        for row, col in stars
        if 0 <= row < dim and 0 <= col < dim
    }
    
    return
    [
        ''.join('*' if (row, col) in valid_stars else '.' for col in range(dim))
        for row in range(dim)
    ]

print(constellation_mapper([(0, 0), (1, 1), (2, 2)], 3))  # Expected: ['*..', '.*.', '..*']
print(constellation_mapper([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)], 3))  # Expected: ['.*.', '***', '.*.']
print(constellation_mapper([], 2))  # Expected: ['..', '..']
print(constellation_mapper([(0, 0), (0, 0), (1, 1)], 2))  # Expected: ['*.', '.*']
print(constellation_mapper([(0, 0), (5, 5)], 3))  # Expected: ['*..', '...', '...']
print(constellation_mapper([(1, 0), (1, 1), (1, 2)], 3))  # Expected: ['...', '***', '...']