#Receba os valores do comprimento, largura e altura de um paralelepípedo. Calcule e mostre seu volume.
#definição de variáveis
comp: float = 0.0
larg: float = 0.0
alt: float = 0.0
vol: float = 0.0

#início
comp = float(input("qual o valor do comprimento do paralelepípedo?"))
larg = float(input("qual o valor da largura do paralelepípedo?"))
alt = float(input("qual o valor da altura do paralelepípedo?"))
vol = (comp * larg * alt)
print ("o volume desse paralelepípedo é:", vol)

#fim