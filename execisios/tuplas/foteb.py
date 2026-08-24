braA =('Palmeiras','Flamengo','Athletico-PR','Fluminense','Cruzeiro','Bahia','Bragantino','Atletico-MG','Corinthians','Coritiba','Botafogo','EC Vitória','São Paulo','Santos','Gremio','Internacional','Mirassol','Remo','Vasco da Gama','Chapecoense')

top5=braA[0:7]

vitoria=(braA[1],braA[2],braA[4],braA[7])

derrota=(braA[11],braA[12],braA[14],braA[18])

empate=(braA[5],braA[6],braA[15])

while True:
    print('--'*20)
    print('lista do brasilerão')
    perg=int(input('''
    [1] top 5 do Brasilerão
    [2] times com mais vitoria
    [3] times com mais derrotas
    [4] times com mais empates
    [0] para sair : '''))
    print('--'*20)
    if perg == 0:
        break
    else:
        if perg == 1:
            print('=='*20)
            print(f'os cinco times do topo são {sorted(top5)}')
            print('=='*20)
        elif perg == 2:
            print('=='*20)
            print(f'os times com mais vitorias são {sorted(vitoria)}')
            print('=='*20)
        elif perg == 3:
            print('=='*20)
            print(f'esse são os times com mais derrotas {sorted(derrota)}')
            print('=='*20)
        elif perg == 4:
            print('=='*20)
            print(f'esses são os times com mais empates {sorted(empate)}')
            print('=='*20)
        else:
            print('Não temos essa infomação')
            
print('Obrigado por usar este programa')
print(f'todos os time sa serie A {sorted(braA)}')