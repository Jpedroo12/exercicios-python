
class Programador:
    def __init__(self, nome, cargo, salario):
        self.nome = nome
        self.cargo = cargo
        self.salario = salario

    def __str__(self):
        atributos = ", ".join(
            f"{chave}={valor}" for chave, valor in self.__dict__.items()
        )
        return f"{self.__class__.__name__}: {atributos}"

class DevBackend(Programador):
    def __init__(self, tecnologia_backend, **kw):
        super().__init__(**kw)
        self.tecnologia_backend = tecnologia_backend

class DevFrontEnd(Programador):
    def __init__(self, tecnologia_frontend, **kw):
        super().__init__(**kw)
        self.tecnologia_frontend = tecnologia_frontend

class DevFullStack(DevBackend, DevFrontEnd):
    def __init__(self, tecnologia_backend, tecnologia_frontend, **kw):
        super().__init__(tecnologia_backend=tecnologia_backend, tecnologia_frontend=tecnologia_frontend, **kw)

dev_backend = DevBackend(
    nome="Gustavo",
    cargo="TI",
    salario=3000,
    tecnologia_backend="Django",
)

dev_frontend = DevFrontEnd(
    nome="Ana",
    cargo="TI",
    salario=3200,
    tecnologia_frontend="React",
)

dev_fullstack = DevFullStack(
    nome="Joao",
    cargo="TI",
    salario=4000,
    tecnologia_backend="Django",
    tecnologia_frontend="React",
)

print(dev_backend)
print(dev_frontend)
print(dev_fullstack)

