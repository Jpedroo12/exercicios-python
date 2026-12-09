class Bicicleta:
    def __init__(self, modelo, ano, valor, cor):
        self.modelo = modelo
        self.ano = ano
        self.valor = valor
        self.cor = cor
    #métodos
    def buzinar(self):
        print("Buzinando! Beep Beep!")

    def parar(self):
        print("A bicicleta parou.")

    def acelerar(self):
        print("A bicicleta está acelerando.")       

def entrada_dados():
    modelo = str(input("Digite o modelo da bicicleta: "))
    ano = int(input("Digite o ano da bicicleta: "))
    valor = float(input("Digite o valor da bicicleta: "))
    cor = str(input("Digite a cor da bicicleta: "))
    return modelo, ano, valor, cor

modelo, ano, valor, cor = entrada_dados()
b1 = Bicicleta(modelo, ano, valor, cor)
print(f"Bicicleta: {b1.modelo}, Ano: {b1.ano}, Valor: {b1.valor}, Cor: {b1.cor}")

def _str_(self):
   return f"{self.__class__.__name__}: {',' .join([f' {chave}={valor}' for chave, valor in self.__dict__.items()])}"

b1.buzinar()
b1.acelerar()
b1.parar()