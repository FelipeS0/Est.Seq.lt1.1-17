#Receba os coeficientes A, B e C de uma equação do 2º grau (AX²+BX+C=0). Calcule e mostre as raízes reais (considerar que a equação possue 2 raízes).
#definição de variáveis
from math import sqrt
A: int = 0
B: int = 0
C: int = 0
delta: float = 0.0
R1: float = 0.0
R2: float = 0.0

#início
A = float(input("qual o valor de A?"))
B = float(input("qual o valor de B?"))
C = float(input("qual o valor de C?"))
delta = float(B**2 - (4 * A * C))
R1 = float((-B + sqrt(delta))/2 * A)
R2 = float((-B - sqrt (delta))/2 * A)
print ("Sua raiz 1 é:", R1)
print ("Sua raiz 2 é:", R2)
#fim