soma = quant = media = 0
maior = menor= 0
res='S'

while res == 'S':
    n=int(input('Digite um numero: '))
    soma +=  n
    quant += 1
    if quant == 1:
        maior = menor = n
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n
    res=str(input('Deseja continuar ? :[S/N]')).upper().strip()[0]
media = soma / quant
print(f'voce digitou {quant} e a media foi {media:.2f}')

print(f'O maior numero digitado foi {maior} e o menor foi {menor}')
