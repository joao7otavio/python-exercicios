# =====================================================
# Escreva um programa que leia um valor em metros
# e o exiba convertido em centimetros e milimetros.
# =====================================================

numero = float(input('Digite um valor em metros: '))
centimetros = numero * 100
milimetros = numero * 1000
print('{}m, em centimetros: {:.0f}cm, e em milímetros: {:.0f}mm'.format(numero, centimetros, milimetros))