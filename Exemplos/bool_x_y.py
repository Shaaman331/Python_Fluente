#Verificacao de idade com bool

idade= input("Digite a sua idade: ")
if idade.isdigit():
    print(f"Ano que vem voce terá {int(idade) + 1} anos")
else:
    print("Digite um numero valido")

#Filtrar arquivos por extensao
arquivos = ["foto.png","notas.txt","logo.jpg"]
imagens = [a for a in arquivos if a.endswith((".png",".jpg"))]
print(imagens) #imprime a lista de imagens

#Verificar senha 
senha = "Python123"

tem_maiuscula = any(c.isupper() for c in senha)
tem_numero = any(c.isdigit() for c in senha)
tamanho_ok = len(senha) >= 8

if tem_maiuscula and tem_numero and tamanho_ok:
    print("Senha válida")
#any() retorna True se pelo menos um caractere passar no teste. Já all() exige que todos passem. 
# O and combina os três resultados.

#Verificar se o valor pode ser sacado da conta
class Conta:
    def __init__(self, saldo):
        self.saldo = saldo

    def pode_sacar(self, valor):
        return valor <= self.saldo

conta = Conta(100)
print(conta.pode_sacar(50))   # True
print(conta.pode_sacar(200))  # False


#Verificar se o valor pode ser sacado da conta
def sacar(self, valor):
    if self.pode_sacar(valor):
        self.saldo -= valor
        return True
    return False