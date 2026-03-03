#Receba 2 números reais. Calcule e mostre a diferença desses valores.
num1: float = 0.0
num2: float = 0.0
dif: float = 0.0

#início
num1 = float(input("qual o valor do primeiro número?"))
num2 = float(input("qual o valor do segundo número?"))
if num1 > num2:
    dif = float(num1 - num2)
else: 
    dif = float(num2-num1)
print ("O valor da diferença é:", dif)
#fim