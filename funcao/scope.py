salario = float(input("Digite o salário do funcionário: "))

def calcular_bonus(bonus):
    global salario
    salario += bonus
    return salario

salario_atualizado = calcular_bonus(500)
print(f"O salário atualizado do funcionário é: {salario_atualizado}")