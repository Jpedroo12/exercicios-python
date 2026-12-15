class Conta:
    def __init__(self, saldo=0, agencia="0001"):
        self.__saldo = saldo
        self.agencia = agencia

    # ÚNICA MUDANÇA: Substituiu o "consultar_saldo(self)" por "@property"
    @property
    def saldo(self):
        return self.__saldo

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print(f"Depósito de R${valor} realizado com sucesso.")
        else:
            print("Valor de depósito inválido.")

    def sacar(self, valor):
        if 0 < valor <= self.__saldo:
            self.__saldo -= valor
            print(f"Saque de R${valor} realizado com sucesso.")
        else:
            print("Valor de saque inválido ou saldo insuficiente.")


conta = Conta(saldo=100)
conta.depositar(50)

# Agora você chama sem os parênteses ()!
print(conta.saldo)
