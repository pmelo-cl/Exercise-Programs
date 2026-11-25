Escribe una función que encuentre la intersección de varias listas ordenadas. Devuelve una nueva lista que contenga los elementos que aparecen en TODAS las listas de entrada, en orden ordenado.

La función debe:
- Devolver los elementos que aparecen en TODAS las listas
- El resultado debe estar ordenado en orden ascendente
- Eliminar duplicados del resultado
- Manejar adecuadamente las entradas vacías o listas vacías
- Si alguna lista está vacía, la intersección está vacía


def list_intersection_finder(lists: list[list[int]]) -> list[int]:


print(list_intersection_finder([[1, 2, 3], [2, 3, 4], [2, 3, 5]]))  # Expected: [2, 3]
print(list_intersection_finder([[1, 2, 3, 4], [2, 4, 6, 8], [4, 8, 12]]))  # Expected: [4]
print(list_intersection_finder([[1, 1, 2, 3], [1, 2, 2, 3], [1, 2, 3, 3]]))  # Expected: [1, 2, 3]
print(list_intersection_finder([[1, 2, 3], [4, 5, 6]]))  # Expected: []
print(list_intersection_finder([]))  # Expected: []
print(list_intersection_finder([[1, 2, 3], []]))  # Expected: []
print(list_intersection_finder([[5]]))  # Expected: [5]