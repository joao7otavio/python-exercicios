# ======================================================
# Faça um programa que leia um numero int
# e mostre na tela o sucessor e o seu antecessor.
# =======================================================

numero = int(input('Digite um número: '))
ant = numero - 1
suc = numero + 1
print('Analisando o número: {}, seu antecessor é: {}, e o seu sucessor é: {} '.format(numero, ant, suc))