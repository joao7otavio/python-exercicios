# Escreva um programa que faça o computador "pensar" em um número de zero a cinco e peça para
# o usuário tentar descobrir qual foi o número escolhido pelo computador. O programa deverá
# escrever na tela se o usuário venceu ou perdeu.

from random import randint
from time import sleep
computador = randint(0, 5)
print('-=-'*20)
print("Vou pensar em um numero de 0 a 5. Tente adivinhar o numero!")
print('-=-'*20)
jogador = int(input('Em que número eu pensei? '))
print('PROCESSANDO...')
sleep(2)
if jogador == computador:
    print('Parabéns! Você conseguiu me vencer!')
else:
    print('Ganhei! Eu pensei no numero {} e não no {}!'.format(computador, jogador))

