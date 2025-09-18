# ========================================================================================
# Faça um algoritmo que leia o preço de um produto
# e mostre seu novo preço. com 5% de desconto.
# ========================================================================================

valor = float(input('Digite o valor do produto: R$'))
novo = valor - (valor * 5/100)

print('O produto que custava {}, na promoção com desconto de 5%\n vai custar R${:.2f}'.format(valor, novo))