# ========================================================================================
# Faça um algoritmo que leia o salário de um funcinário
# e mostre seu novo salário, com 15% de aumento.
# ========================================================================================

salario = float(input('Digite seu salário: '))
novosalario = salario + (salario * 15/100)

print('Parabéns!! seu salário que era: {:.2f}, teve um aumento de 15%, seu novo salário é: {:.2f}'.format(salario, novosalario))