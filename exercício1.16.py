#Receba a quantidade de horas trabalhadas, o valor por hora, o percentual de desconto e o número de dependentes. Calcule o salário que serão as horas trabalhadas x o valor por hora. Calcule o salário líquido (= Salário Bruto – desconto). A cada dependente será acrescido R$ 100 no Salário Líquido. Exiba o salário a receber.
#definição de variáveis
qntd_h_t: int = 0
vlr_h: float = 0.0
p_dscnt: float = 0.0
dscnt: float = 0.0
num_dep: int = 0
dep: int = 0
salário_B: float = 0.0
salário_L: float = 0.0

#início
qntd_h_t = int(input("Qual o total de horas trabalhadas?"))
vlr_h = float(input("Qual o valor por hora ganho?"))
p_dscnt = float(input("Qual o valor da porcentagem de desconto? (número real)"))
num_dep = int(input("Qual o número de dependentes?"))
salário_B = (qntd_h_t * vlr_h)
p_dscnt = (p_dscnt/100)
dscnt = (p_dscnt * salário_B)
dep = (num_dep * 100)
salário_L = (salário_B - dscnt + dep)
print ("Seu salário bruto é:", salário_B)
print ("Seu salário líquido é:", salário_L)
#fim