#Receba o ano de nascimento e o ano atual. Calcule e mostre a sua idade e quantos anos terá daqui a 17 anos.
#definição de variáveis
ano_atual: int = 0
ano_nas: int = 0
idade: int = 0
idd_17: int = 0

# início
ano_atual = int(input("Qual o ano atual?"))
ano_nas = int(input("Qual o seu ano de nascimento?"))
idade = (ano_atual - ano_nas)
idd_17 = (idade + 17)
print ("Sua idade é:", idade)
print ("Sua idade daqui 17 anos será:", idd_17)
#fim