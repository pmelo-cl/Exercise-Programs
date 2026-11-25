Dada una cadena s, encuentra el número mínimo de cortes necesarios para particionarla de manera que cada subcadena resultante sea un palíndromo.

- Devuelve el número mínimo de cortes (un entero)
- Una cadena de longitud 1 requiere 0 cortes
- Una cadena vacía requiere 0 cortes

def palindrome_partitioner(s: str) -> int:

print(palindrome_partitioner("aab"))  # Expected: 1
print(palindrome_partitioner("aba"))  # Expected: 0
print(palindrome_partitioner("abc"))  # Expected: 2