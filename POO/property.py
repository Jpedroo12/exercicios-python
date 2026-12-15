class Foo:
    def __init__(self, x=None):
        self._x = x

    @property
    def x(self):
        return self._x or 0

    @x.setter
    def x(self, value):
        valor_atual = self._x or 0
        novo_valor = value or 0
        self._x = valor_atual + novo_valor

    @x.deleter
    def x(self):
        self._x = 10

foo = Foo(10)
print(foo.x)

foo.x = 10
print(foo.x)

del foo.x
print(foo.x)
