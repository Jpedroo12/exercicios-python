def somar(a, b):
    return a + b

def subtrair(a,b):
    return a - b


def exibir_resultado(a, b, resultado):
    print(f'O Resultado Da Soma De {a} e {b} é: {resultado}')

exibir_resultado(3, 5, somar(3, 5))
exibir_resultado(5, 5, subtrair(5, 5))

op = somar

print(op(15,14))