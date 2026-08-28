num = [int(input('Digite um numero: ')),
       int(input('Digite outro numero: ')),
       int(input('Digite mais um numero: ')),
       int(input('Digite o ultimo numero: '))]
print(f'voce digitou {num} varores')
print(f'voce digitou 9 {num.count(9)} vezes')
if 3 in num:
    print(f'voce digitou 3 {num.index(3)+1}°possição')
else:
     print('não temos essa informação')
print('os valores pares digitados foram',end=' ')
for n in num:
    if n % 2 == 0:
        print(f'{n}',end=' ')
