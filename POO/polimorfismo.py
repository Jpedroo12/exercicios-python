class Passaro:
    def voar(self):
        print("Voando como um pássaro")

class Pardal(Passaro):
    def voar(self):
        print("Voando como um pardal")

class Avestruz(Passaro):
    def voar(self):
        print("Não posso voar")

def plano_voo(obj):
    obj.voar()

p1 = Pardal()
p2 = Avestruz()

plano_voo(p1)
plano_voo(p2)

