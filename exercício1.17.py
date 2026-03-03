#Calcule a quantidade de litros gastos em uma viagem, sabendo que o automóvel faz 12 km/l. Receber o tempo de percurso e a velocidade média.
t_percurso: float = 0.0
v_média: int = 0
l_gasto: float = 0.0
distância_km: float = 0.0

#início
t_percurso = float(input("Qual o tempo do percurso? (Em horas)"))
v_média = float(input("Qual a velocidade média?"))
distância_km = (t_percurso * v_média)
l_gasto = (distância_km/12)
print ("Seu gasto em litros foi:", l_gasto)
print ("Sua distância percorrida foi:", distância_km)
#fim
