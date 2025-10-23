# Peça o valor que o usuário deseja sacar.
#  O sistema só deve permitir saques múltiplos de 10.
#  Caso contrário,
#  exiba “Valor inválido para saque.” 
# Se o valor for válido, exiba “Saque autorizado.”

print('Para efutar o saque, digite o valor desejado')
saque= int(input('Valor do saque: '))
if saque % 10 == 0:
    print('Saque autorizado')
else:
    print('Valor inválido para saque')