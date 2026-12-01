print("Tuplas em Python")

# Tuplas armazenam valores em sequencia e, ao contrario das listas, nao podem
# ser alteradas depois de criadas.
print("\n1. Declarando tuplas")
frutas = (
    "laranja",
    "pera",
    "uva",
)
print(frutas)

# tuple() transforma uma sequencia em tupla.
letras = tuple("python")
print(letras)

# Uma lista tambem pode ser convertida em tupla.
numeros = tuple([1, 2, 3, 4])
print(numeros)

# A virgula e necessaria para criar uma tupla com apenas um elemento.
pais = ("Brasil",)
print(pais)

# O indice da primeira posicao e 0; indices acessam valores especificos.
print("\n2. Acesso direto")
frutas = ("maca", "laranja", "uva", "pera")
print(frutas[0])
print(frutas[2])

# Indices negativos contam a partir do fim: -1 e o ultimo elemento.
print("\n3. Indices negativos")
print(frutas[-1])
print(frutas[-3])

# Tuplas podem conter outras tuplas. O primeiro indice seleciona a tupla
# interna e o segundo seleciona um valor dentro dela.
print("\n4. Matrizes")
matriz = (
    (1, "a", 2),
    ("b", 3, 4),
    (6, 5, "c"),
)
print(matriz[0])
print(matriz[0][0])
print(matriz[0][-1])
print(matriz[-1][-1])

# Fatiamentos selecionam trechos; o limite final nao e incluido.
# O terceiro valor define o passo, e um passo -1 percorre a tupla ao contrario.
print("\n5. Fatiamento")
tupla = ("p", "y", "t", "h", "o", "n")
print(tupla[2:])
print(tupla[:2])
print(tupla[1:3])
print(tupla[0:3:2])
print(tupla[::])
print(tupla[::-1])

# Um for visita cada elemento. enumerate() tambem fornece o indice.
print("\n6. Iterando tuplas")
carros = ("gol", "celta", "palio")
for carro in carros:
    print(carro)

for indice, carro in enumerate(carros):
    print(f"{indice}: {carro}")

# count() informa quantas vezes um valor aparece na tupla.
print("\n7. Count (contar ocorrencias)")
cores = ("vermelho", "azul", "verde", "azul")
print(cores.count("vermelho"))
print(cores.count("azul"))
print(cores.count("verde"))

# index() retorna a posicao da primeira ocorrencia do valor.
print("\n8. Index (encontrar indice)")
linguagens = ("python", "js", "c", "java", "csharp")
print(linguagens.index("java"))
print(linguagens.index("python"))

# len() retorna a quantidade de elementos da tupla.
print("\n9. Len (tamanho da tupla)")
linguagens = ("python", "js", "c", "java", "csharp")
print(len(linguagens))
