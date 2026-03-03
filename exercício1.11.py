#Receba o raio de uma circunferência. Calcule e mostre o comprimento da circunferência.
#definição de variáveis
raio_c: float = 0.0
comp_c: float = 0.0

#início
raio_c = float(input("Qual o tamanho do raio da circunferência?"))
comp_c = (2 * 3.14 * raio_c)
print (f"O valor da circunferência é: {comp_c:.2f}")
#fim