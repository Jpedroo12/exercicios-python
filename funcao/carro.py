def exibir_carro(marca, modelo, **kwargs):
    print(f"Marca: {marca}\nModelo: {modelo}")

    for chave, valor in kwargs.items():
        print(f"{chave.title()}: {valor}")

exibir_carro(
    "Toyota", "Corolla", ano = 2022, cor = "Prata", preco = 9000, roda = "Aço"
)