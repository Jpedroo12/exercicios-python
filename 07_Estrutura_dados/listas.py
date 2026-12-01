print("Listas em Python")

# Uma lista armazena varios valores em uma sequencia que pode ser alterada.
print("\n1. Declarando listas")
frutas = ["laranja", "maca", "uva"]
print(frutas)

# Colchetes vazios criam uma lista sem elementos.
frutas_vazias = []
print(frutas_vazias)

# list() transforma uma sequencia de caracteres em uma lista de letras.
letras = list("python")
print(letras)

# range(10) gera os numeros de 0 a 9, que sao armazenados na lista.
numeros = list(range(10))
print(numeros)

# Uma lista pode reunir valores de tipos diferentes.
carro = ["Ferrari", "F8", 4200000, 2020, 2900, "Sao Paulo", True]
print(carro)

# O indice da primeira posicao e 0; indices acessam valores especificos.
print("\n2. Acesso direto")
frutas = ["maca", "laranja", "uva", "pera"]
print(frutas[0])
print(frutas[2])

# Indices negativos contam a partir do fim: -1 e o ultimo elemento.
print("\n3. Indices negativos")
print(frutas[-1])
print(frutas[-3])

# Matrizes sao listas que contem outras listas; use dois indices para acessar
# uma posicao: o primeiro seleciona a linha e o segundo, o elemento.
print("\n4. Matrizes")
matriz = [
    [1, "a", 2],
    ["b", 3, 4],
    [6, 5, "c"],
]
print(matriz[0])
print(matriz[0][0])
print(matriz[0][-1])
print(matriz[-1][-1])

# Fatiamentos selecionam trechos; o limite final nao e incluido.
# O terceiro valor define o passo, e um passo -1 percorre a lista ao contrario.
print("\n5. Fatiamento")
lista = ["p", "y", "t", "h", "o", "n"]
print(lista[2:])
print(lista[:2])
print(lista[1:3])
print(lista[0:3:2])
print(lista[::])
print(lista[::-1])

# Um for visita cada elemento. enumerate() tambem fornece o indice.
print("\n6. Iterando listas")
carros = ["gol", "celta", "palio"]
for carro in carros:
    print(carro)

for indice, carro in enumerate(carros):
    print(f"{indice}: {carro}")

# Compreensoes criam listas a partir de uma sequencia; podem filtrar ou
# transformar os valores durante a criacao.
print("\n7. Compreensao de listas")
numeros = [1, 30, 21, 2, 9, 65, 34]
pares = [numero for numero in numeros if numero % 2 == 0]
print(pares)

numeros = [1, 30, 21, 2, 9, 65, 34]
quadrados = [numero**2 for numero in numeros]
print(quadrados)

# append() adiciona um unico elemento ao final, mesmo que ele seja outra lista.
print("\n8. Append (adicionar elemento)")
lista = []
lista.append(1)
lista.append("Python")
lista.append([40, 30, 20])
print(lista)

# clear() remove todos os elementos da propria lista.
print("\n9. Clear (limpar lista)")
lista = [1, "Python", [40, 30, 20]]
print(lista)
lista.clear()
print(lista)

# copy() cria uma copia superficial da lista.
print("\n10. Copy (copiar lista)")
lista = [1, "Python", [40, 30, 20]]
lista_copiada = lista.copy()
print(lista_copiada)

# count() informa quantas vezes um valor aparece na lista.
print("\n11. Count (contar ocorrencias)")
cores = ["vermelho", "azul", "verde", "azul"]
print(cores.count("vermelho"))
print(cores.count("azul"))
print(cores.count("verde"))

# extend() acrescenta ao final os elementos de outro iteravel.
print("\n12. Extend (estender lista)")
linguagens = ["python", "js", "c"]
print(linguagens)
linguagens.extend(["java", "csharp"])
print(linguagens)

# index() retorna a posicao da primeira ocorrencia do valor.
print("\n13. Index (encontrar indice)")
linguagens = ["python", "js", "c", "java", "csharp"]
print(linguagens.index("java"))
print(linguagens.index("python"))

# pop() remove e retorna um elemento; sem indice, remove o ultimo.
print("\n14. Pop (remover pelo indice)")
linguagens = ["python", "js", "c", "java", "csharp"]
print(linguagens.pop())
print(linguagens.pop())
print(linguagens.pop())
print(linguagens.pop(0))

# remove() exclui a primeira ocorrencia do valor informado.
print("\n15. Remove (remover pelo valor)")
linguagens = ["python", "js", "c", "java", "csharp"]
linguagens.remove("c")
print(linguagens)

# reverse() inverte a ordem dos elementos na propria lista.
print("\n16. Reverse (inverter lista)")
linguagens = ["python", "js", "c", "java", "csharp"]
linguagens.reverse()
print(linguagens)

# sort() ordena a propria lista. reverse=True inverte a ordem; key define
# o criterio de comparacao, como o tamanho de cada texto.
print("\n17. Sort (ordenar lista)")
linguagens = ["python", "js", "c", "java", "csharp"]
linguagens.sort()
print(linguagens)

linguagens = ["python", "js", "c", "java", "csharp"]
linguagens.sort(reverse=True)
print(linguagens)

linguagens = ["python", "js", "c", "java", "csharp"]
linguagens.sort(key=lambda linguagem: len(linguagem))
print(linguagens)

linguagens = ["python", "js", "c", "java", "csharp"]
linguagens.sort(key=lambda linguagem: len(linguagem), reverse=True)
print(linguagens)

# len() retorna a quantidade de elementos da lista.
print("\n18. Len (tamanho da lista)")
linguagens = ["python", "js", "c", "java", "csharp"]
print(len(linguagens))

# sorted() devolve uma nova lista ordenada e preserva a lista original.
print("\n19. Sorted (ordenar sem alterar a lista original)")
linguagens = ["python", "js", "c", "java", "csharp"]
print(sorted(linguagens, key=lambda linguagem: len(linguagem)))
print(sorted(linguagens, key=lambda linguagem: len(linguagem), reverse=True))
