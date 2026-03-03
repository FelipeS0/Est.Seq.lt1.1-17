#Receba o valor de um depósito em poupança. Calcule e mostre o valor após 1 mês de aplicação sabendo que rende 1,3% a. m.
#definição de variáveis
poupança: float = 0.0
rendimento: float = 0.0
T_aplicação: float = 0.0

#início
poupança = float(input("qual o valor da sua poupança?"))
rendimento = float(0.013 * poupança)
T_aplicação = float(poupança + rendimento)
print ("o valor da aplicação será:", T_aplicação)
#fim