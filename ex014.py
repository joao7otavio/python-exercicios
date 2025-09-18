# ========================================================================================
# Escreva um programa que converta uma temperatura digitada em ºC e converta para ºF.
# ========================================================================================

C = float(input('Informe a temperatura em Celsius(ºC): '))
F = C * 9 / 5  + 32

print('A temperatura de {}ºC corresponde a {}ºF'.format(C, F))