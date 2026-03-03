#Receba 2 ângulos de um triângulo. Calcule e mostre o valor do 3º ângulo.
#definição de variáveis
ang_1: int = 0
ang_2: int = 0
ang_3: int = 0

#início
ang_1 = int(input("Qual o valor do ângulo 1?"))
ang_2 = int(input("Qual o valor do ângulo 2?"))
ang_3 = (180 - ang_1 - ang_2)
print ("O terceiro ângulo é:", ang_3)
#fim