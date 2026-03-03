#Receba os valores em x e y. Efetua a troca de seus valores e mostre seus conteúdos.
#definição de variáveis
x: int = 0
y: int = 0
aux: int = 0

#início
x = int(input("qual o valor de x?"))
y = int(input("qual o valor de y?"))
aux = int(x)
x = aux
x = y
y = aux
print ("o valor de x agora é:", x)
print("o valor de y agora é:", y)
#fim