#Receba a base e a altura de um triângulo. Calcule e mostre a sua área.

#definição de variáveis
base: int
altura: int
área: int

#início
base = int(input("Qual o tamanho base do triângulo?"))
altura = int(input("Qual o tamanho da altura do triângulo?"))
área = ((base * altura)/2)
print ("A área do triângulo é:", área)
#fim