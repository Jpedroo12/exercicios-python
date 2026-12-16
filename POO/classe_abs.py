from abc import ABC, abstractclassmethod, abstractproperty

class ControleRemoto(ABC):
    @abstractclassmethod
    def Ligar(self):
        pass
    @abstractclassmethod
    def Desligar(self):
        pass
    @property
    @abstractproperty
    def marca(self):
        pass

class ControleTV(ControleRemoto):
    def Ligar(self):
        print('Ligando a TV')
    def Desligar(self):
        print('Desligando a tv')

controle = ControleTV()
controle.Ligar()
controle.Desligar()
print(controle.marca)
