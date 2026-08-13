tempo = float(input('Tempo de casa: '))
salario = float(input('Salário: '))
setor = input('Informe o Setor: ').upper()
print(setor)

if setor == 'A' or tempo >= 3:
    aumento = salario * 0.18
    reajuste = '18%'

else:
    aumento = salario * 0.09
    reajuste = '9%'

novo_salario = salario + aumento

print("\n======= RESULTADO =======")
print(f'Aumento de {aumento}')
print(f'Reajuste de {reajuste}')
print(f'Salário reajustado {novo_salario}')