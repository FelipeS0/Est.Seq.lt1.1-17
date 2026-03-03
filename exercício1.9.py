#Receba os 2 números inteiros. Calcule e mostre a soma dos quadrados.
#definição de variáveis
num1: int = 0
num2: int = 0
q1: int = 0
q2: int = 0
soma: int = 0

#início
num1 = float(input("qual o valor do primeiro número?"))
num2 = float(input("qual o valor do segundo número?"))
q1 = (num1**2)
q2 = (num2**2)
soma = (q1 + q2)
print ("a soma do quadrado dos números é:", soma)
#fim