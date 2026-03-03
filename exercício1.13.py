#Receba a quantidade de alimento em quilos. Calcule e mostre quantos dias durará esse alimento sabendo que a pessoa consome 50g ao dia.
#definição de variáveis
al_kg: int = 0
al_g: int = 0
dias: int = 0
cons_d: int = 0

#início
al_kg = int(input("Qual a quantidade de alimento em KG?"))
al_g = (al_kg * 1000)
cons_d = (50)
dias = (al_g / cons_d)
print("A quantidade de tempo que irá durar será:", dias)
#fim