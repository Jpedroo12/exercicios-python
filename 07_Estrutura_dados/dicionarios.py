def separar(secao):
    print(f"\n{secao}")
    print("_" * 30)


# 1. Criando um dicionário

separar("1. Criando um dicionário")

pessoa = {
    "nome": "João",
    "idade": 18,
    "cidade": "São Paulo",
}

print("Primeira forma:")
print(pessoa)

pessoa = dict(
    nome="João",
    idade=19,
    cidade="São Paulo",
)

print("\nSegunda forma:")
print(pessoa)


# 2. Adicionando e alterando elementos

separar("2. Adicionando e alterando elementos")

pessoa["telefone"] = "12345-6789"
print("Após adicionar o telefone:")
print(pessoa)

pessoa["idade"] = 20
print("\nApós alterar a idade:")
print(pessoa)


# 3. Acessando elementos

separar("3. Acessando elementos")

print("Nome:", pessoa["nome"])
print("Cidade:", pessoa.get("cidade", "Cidade não encontrada"))
print("Chave inexistente:", pessoa.get("estado", "Chave não encontrada"))


# 4. Métodos de dicionários

separar("4. Métodos de dicionários")

pessoa_copy = pessoa.copy()
print("copy():")
print(pessoa_copy)

pessoa_fromkeys = dict.fromkeys(["nome", "idade", "cidade"])
print("\nfromkeys():")
print(pessoa_fromkeys)

print("\nkeys():")
print(pessoa.keys())

print("\nvalues():")
print(pessoa.values())

print("\nExiste a chave 'nome'?")
print("nome" in pessoa)

print("\nsetdefault():")
print(pessoa.setdefault("estado", "Não informado"))
print(pessoa)

pessoa.update({
    "idade": 30,
    "cidade": "Rio de Janeiro",
})
print("\nupdate():")
print(pessoa)

idade_removida = pessoa.pop("idade")
print("\npop():")
print("Idade removida:", idade_removida)
print(pessoa)

chave, valor = pessoa.popitem()
print("\npopitem():")
print("Item removido:", chave, valor)
print(pessoa)


# 5. Dicionário aninhado

separar("5. Dicionário aninhado")

pessoas = {
    "joao@gmail.com": {
        "nome": "João",
        "idade": 20,
        "cidade": "São Paulo",
    },
    "maria@gmail.com": {
        "nome": "Maria",
        "idade": 25,
        "cidade": "Rio de Janeiro",
    },
    "lucia@gmail.com": {
        "nome": "Lúcia",
        "idade": 22,
        "cidade": "Belo Horizonte",
    },
}

print("Nome da pessoa Maria:")
print(pessoas["maria@gmail.com"]["nome"])


# 6. Percorrendo dicionários

separar("6. Percorrendo dicionários")

print("Percorrendo pelas chaves:")
for chave in pessoas:
    print(chave, pessoas[chave])

print("\nPercorrendo com items():")
for chave, valor in pessoas.items():
    print(chave, valor)


# 7. Removendo todos os elementos

separar("7. Removendo todos os elementos")

pessoa.clear()
print("Dicionário após clear():")
print(pessoa)
