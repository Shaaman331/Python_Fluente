class Conta:
    def __init__(self, usuario, saldo):
        self.usuario = usuario
        self.saldo = saldo

    # Ação: muda o saldo
    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            return True
        return False

    # Perguntas: só respondem True ou False
    def pode_sacar(self, valor):
        return valor <= self.saldo

    def tem_mais_que(self, valor):
        return self.saldo > valor

    def esta_negativada(self):
        return self.saldo < 0

    def __bool__(self):
        return self.saldo > 0

    # Seu próximo método: pertence_a


# Programa que usa a classe
ana = Conta("Ana", 100)

print(ana.depositar(50))      # True
print(ana.saldo)              # 150
print(ana.pode_sacar(200))    # False: 200 <= 150
print(ana.tem_mais_que(100))  # True:  150 > 100
print(ana.esta_negativada())  # False: 150 < 0

if ana:                       # chama o __bool__
    print(f"{ana.usuario} tem saldo: {ana.saldo}")
#Verificar se o valor pode ser sacado da conta

class Conta:
    def __init__(self, usuario, saldo):
        self.usuario = usuario
        self.saldo = saldo

    # Ação: muda o saldo
    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            return True
        return False

    # Perguntas: só respondem True ou False
    def pode_sacar(self, valor):
        return valor <= self.saldo

    def tem_mais_que(self, valor):
        return self.saldo > valor

    def esta_negativada(self):
        return self.saldo < 0

    def __bool__(self):
        return self.saldo > 0

    # Seu próximo método: pertence_a


# Programa que usa a classe
ana = Conta("Ana", 100)

print(ana.depositar(50))      # True
print(ana.saldo)              # 150
print(ana.pode_sacar(200))    # False: 200 <= 150
print(ana.tem_mais_que(100))  # True:  150 > 100
print(ana.esta_negativada())  # False: 150 < 0

if ana:                       # chama o __bool__
    print(f"{ana.usuario} tem saldo: {ana.saldo}")
#Verificar se o valor pode ser sacado da conta

class Conta:
    def __init__(self, usuario, saldo):
        self.usuario = usuario
        self.saldo = saldo

    # Ação: muda o saldo
    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            return True