class Servidor:
    def __init__(self, nome, ip, online=True):
        self.nome = nome
        self.ip = ip
        self.online = online

    def responder_ping(self):
        print("Pong! Servidor ativo.")

    def desligar(self):
        self.online = False
        print("Desligando servidor...")


servidor_1 = Servidor('Servidor 1', '192.168.1.10', False)
servidor_2 = Servidor('Servidor 2', '193.167.2.10', True)

servidor_1.responder_ping()

print(f"Servidor 1 está online? {servidor_1.online}")
servidor_2.desligar()

print(servidor_1.online)

