# ========================================================================================
# Crie um programa que leia quanto dinheiro uma pessoa tem na carteira
# e mostre quantos Dolares ela pode comprar (dolar = 5.56)
# ========================================================================================

valorReal = float(input('Digite o valor em Real R$: '))
valorDolar = 5.56
conversao = valorReal / valorDolar

print('Seu valor em Real R$: {:.2f} | Convertido para Dolar: {:.2f}'.format(valorReal, conversao))