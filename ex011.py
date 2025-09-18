# ========================================================================================
# Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua
# area e a quantidade de tinta necessaria para pinta-la, sabendo que cada litro
# de tinta, pinta uma área de 2m².
# ========================================================================================

altura = float(input('Digite a altura da parede em metros: '))
largura = float(input('Digite a largura da parede em metros: '))
area = altura * largura
tinta = area / 2
print('Sua parede tem a dimensão de {}x{} e sua área é de {}m2.'.format(altura, largura, area))
print('Para pintar essa parede, você precisará de {}l de tinta.'.format(tinta))