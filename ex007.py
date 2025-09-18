
# ==================================================
# Desenvolva um programa que leia as duas notas
# de um aluno, calcule e mostre sua média.
# ==================================================

n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
media = (n1 + n2) / 2

print('Sua primeira nota é: {:.1f}, e sua segunda nota é: {:.1f}. Sua media é: {:.1f}'.format(n1, n2, media))