class Pesssoa:
    def __init__(self, nome=None , idade=None):
        self.nome = nome
        self.idade = idade
    
    @classmethod    
    def criar_de_data_nascimento(cls, ano, mes, dia, nome):
        idade = 2026 - ano
        return cls(nome, idade)

    @staticmethod
    def maior_idade(idade):
        return idade >= 18

p = Pesssoa.criar_de_data_nascimento(2000, 3, 1, 'Edu')
print('Nome:', p.nome, 'Idade:', p.idade)

print('É maior de idade?', Pesssoa.maior_idade(20))
print('É maior de idade?', Pesssoa.maior_idade(15))
        