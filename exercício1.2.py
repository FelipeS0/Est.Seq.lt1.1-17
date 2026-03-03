#Receba o salário de um funcionário e mostre o novo salário com reajuste de 15%.

#definição de variáveis
salário: float = 0.0
reajuste: float = 0.0
salárionovo: float = 0.0

#início
salário = float(input("qual o seu salário atual?"))
reajuste = (0.15 * salário)
salárionovo = (salário + reajuste)
print ("Seu salário novo é:", salárionovo) 
#fim