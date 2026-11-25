Escribe una función que encuentre el elemento máximo en cada ventana deslizante de tamaño k en un arreglo. Devuelve una lista de los máximos para cada posición de ventana.

La función debe:
- Deslizar una ventana de tamaño k a través del arreglo
- Encontrar el elemento máximo en cada posición de la ventana
- Devolver una lista de valores máximos
- Manejar casos límite (arreglo vacío, k <= 0, k > longitud del arreglo)
- Devolver una lista vacía para entradas no válidas

def sliding_window_maximum(nums: list[int], k: int) -> list[int]:

print(sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3))  # Expected: [3, 3, 5, 5, 6, 7]
print(sliding_window_maximum([1, 2, 3, 4, 5], 2))  # Expected: [2, 3, 4, 5]
print(sliding_window_maximum([5, 4, 3, 2, 1], 1))  # Expected: [5, 4, 3, 2, 1]
print(sliding_window_maximum([1, 2, 3], 3))  # Expected: [3]
print(sliding_window_maximum([1, 2, 3], 4))  # Expected: []
print(sliding_window_maximum([], 2))  # Expected: []
print(sliding_window_maximum([1, 2, 3], 0))  # Expected: []