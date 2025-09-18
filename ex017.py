# ========================================================================================
# Faça um programa que leia o comprimento do cateto OP e do AD de um triangulo
# retangulo calcule e mostre o comprimento de hipotenusa
# ========================================================================================

from math import hypot
catOp = float(input('Comprimento do Cateto Oposto: '))
catAd = float(input('Comprimento do Cateto Adjacente: '))
hipo = hypot(catOp, catAd)

print('A Hipotenusa vai medir {:.2f}'.format(hipo))