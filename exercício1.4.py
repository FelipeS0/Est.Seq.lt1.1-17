#Receba a temperatura em graus Celsius. Calcule e mostre a sua temperatura convertida em fahrenheit F = (9*C+160) /5
#definição de variáveis

celsius: float = 0.0
fahrenheit: float = 0.0

#início
celsius = float(input("Qual a temperatura em celsius?"))
fahrenheit = ((9*celsius+160) /5)
print ("a temperatura em fahrenheit é:", fahrenheit)
#fim