#Classe Usuario(Pai)
class Usuario:
    def __init__(self, nome, email, senha):
        self.nome = nome
        self.email = email
        self.senha = senha
#Método para autenticar a senha
    def autenticar(self, senha):
        if senha == self.senha:
            print("Autenticado com sucesso!")
            return True
        else:
            print("Senha incorreta. Acesso negado!")
            return False

#Classe Adm(Filho)
class Administrador(Usuario):
    def __init__(self, nome, email, senha):
        super().__init__(nome, email, senha)

#Método para alterar a senha do usuario
    def Alterar_senha_Usuario(self, usuario_alvo, nova_senha):
        usuario_alvo.senha = nova_senha


#Cadastro e teste do usuário
print("=== Acesso do usuário ===")
nome_usuario = input("Nome: ")
email_usuario = input("E-mail: ")
senha_usuario = input("Crie uma senha: ")

Usuario1 = Usuario(nome_usuario, email_usuario, senha_usuario)
Usuario1.autenticar(input("Digite sua senha para entrar: "))
    


# Cadastro e teste do administrador
print("\n=== Acesso do administrador ===")
nome_administrador = input("Nome: ")
email_administrador = input("E-mail: ")
senha_administrador = input("Crie uma senha: ")


Adm1 = Administrador(
    nome_administrador,
    email_administrador,
    senha_administrador,
)
Adm1.autenticar(input("Digite a senha do administrador: "))


# Alteração e teste da senha do usuário
resposta = int(input('Quer alterar a senha de um Usuário?\n 1-Sim\n 2-Não\n'
' '))
if resposta == 1:
    print("\n=== Alteração de senha ===")
    nova_senha = input("Digite a nova senha do usuário: ")
    Adm1.Alterar_senha_Usuario(Usuario1, nova_senha)
    
    print("\nTeste com a nova senha:")
    Usuario1.autenticar(nova_senha)

    print("\nTeste com a senha antiga:")
    Usuario1.autenticar(senha_usuario)
else:
    print('Obrigado por usar o sistema')
