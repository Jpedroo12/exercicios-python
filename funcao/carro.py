#keyword-only and positional-only arguments
def criar_carro(modelo ,ano, placa,/,*, marca, motor, **kwargs):
    print(f"Modelo: {modelo}\nAno: {ano}\nPlaca: {placa}\nMarca: {marca}\nMotor: {motor}")

    for chave, valor in kwargs.items():
        print(f"{chave.title()}: {valor}")

criar_carro(
    "Corolla", 2022, "ABC-1234", marca = "Toyota", motor = "2.0 Turbo"
)