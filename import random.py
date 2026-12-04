import random
participantes=int(input('Digite o numero de participantes:'))
p_lista=range(1, participantes + 1)

numero_sorteado = random.choice(p_lista)

print('Número sorteado:', numero_sorteado)