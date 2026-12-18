class Pedido:
    def __init__(self, cliente, valor, status = 'Pendente'):
        self.cliente = cliente
        self.valor = valor
        self.status = status

    def aprovar(self):
        self.status = 'Aprovado'
        print(f'Pedido do {self.cliente}, foi {self.status}!')

    def reprovar(self):
        self.status = 'Recusado'
        print(f'Pedido do {self.cliente}, foi {self.status}!')

    def gerar_json(self):
        valor = self.valor * 1.65 #taxação
        return {'cliente': self.cliente, 'valor': valor, 'status': self.status}
 
print('Primeiro Pedido, status dele e json')
p1 = Pedido("Empresa X", 150.0)
p1.aprovar()
print(p1.gerar_json())

print('Segundo Pedido, status dele e json')
p2 = Pedido("Empresa Y", 300.0)
p2.reprovar()
print(p2.gerar_json())


