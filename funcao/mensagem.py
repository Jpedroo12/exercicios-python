def exibir_mensagem():
    print('Olá Bem vindo ao meu programa!')

def exibir_segunda_mensagem(nome):
    print(f'Olá, {nome}! o que gostaria de fazer?')

def exibir_terceira_mensagem(nome = 'Visitante'):
    print(f'Olá, {nome}!')




exibir_mensagem()
exibir_segunda_mensagem('Ana')
exibir_terceira_mensagem()
exibir_terceira_mensagem(nome='Carlos')