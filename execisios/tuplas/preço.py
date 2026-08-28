materia=['pacote A4' ,4.25,
         'caixa de lapis',5.10,
         'coxinha',10.00,
         'caixa de pregos',25.00,
         'caderno',10.00]

for i in range(0,len(materia)):
    if i % 2 == 0:
        print(f'{materia[i]:.<30}',end=' ')
    else:
        print(f'R${materia[i]:7.2f}')
