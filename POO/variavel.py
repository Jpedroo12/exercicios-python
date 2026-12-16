class Estudante:
    escola = 'Etec'

    def __init__(self,nome, matricula):
        self.nome = nome
        self.matricula = matricula

    def __str__(self):
        return f'{self.nome} - {self.matricula} - {self.escola}'

def mostrar_valores(*objs):
    for obj in objs:
        print(obj)

Aluno1 = Estudante('Rodrigo','54')
Aluno2 = Estudante('Aline', '63')

mostrar_valores(Aluno1, Aluno2)

Aluno1.matricula = 50
Aluno2.matricula = 45

Estudante.escola = 'Fatec'
mostrar_valores(Aluno1, Aluno2)
