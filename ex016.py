 # ========================================================================================
 # Crie uma função que leia um número Real qualquer pelo teclado e mostre
 # na tela a sua porção Inteira
# ========================================================================================

from math import trunc

numero = float(input('Digite um valor: '))
print('O valor digitado foi {} e a sua porção Inteira é {}'.format(numero, trunc(numero)))