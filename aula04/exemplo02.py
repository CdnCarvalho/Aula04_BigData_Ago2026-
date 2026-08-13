pontos = int(input('Informe os pontos: '))

if pontos >= 100:
    total_pontos = pontos + 10
    print(f'Excelente! Agora você tem {total_pontos} pontos')

elif pontos >= 50:
    total_pontos = pontos + 5
    print(f'Bom desempenho! Agora você tem {total_pontos} pontos')

elif pontos >= 30:
    total_pontos = pontos + 2
    print(f'Desempenho satisfatório! Agora você tem {total_pontos} pontos')

else:
    print(f'Você não terá bônus. Pontuação {pontos}')