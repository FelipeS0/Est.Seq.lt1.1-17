#Receba os valores de 2 catetos de um triângulo retângulo. Calcule e mostre a hipotenusa.
#definição de variáveis
from math import sqrt
cateto_1: float = 0.0
cateto_2: float = 0.0
hipotenusa: float = 0.0
 
#início
cateto_1 = float(input("Qual o valor do primeiro cateto?"))
cateto_2 = float(input("Qual o valor do segundo cateto?"))
hipotenusa = (((cateto_1**2) + (cateto_2**2))**0.5)
print ("o valor da sua hipotenusa é:", hipotenusa)
