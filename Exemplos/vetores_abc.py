#Emulacao de tipos numericos com vetores
import math

#Criando a classe Vector que representa um vetor bidimensional
class Vector:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

#Criando o metodo repr para representar o vetor como uma string
    def __repr__(self):
        return f'Vector({self.x!r}, {self.y!r})'


#Criando o metodo abs para calcular o modulo do vetor
    def __abs__(self):
        return math.hypot(self.x, self.y)

#Criando o metodo bool para verificar se o vetor e nulo ou nao
    def __bool__(self):
        return bool(abs(self))

#Criando o metodo add para somar dois vetores
    def __add__(self, other):
        x = self.x + other.x
        y = self.y + other.y
        return Vector(x, y)

#Criando o metodo mul para multiplicar um vetor por um escalar
    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)
    