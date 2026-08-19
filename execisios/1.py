quant=soma=0

while True:#enquanto verdade
    n = int(input('Digite um numero [999 para parar] : '))#pergunte o numero
    if n == 999:#se 999 for digitado
        break#vai parar o enqunto
    soma = soma + n#a soma dos valores digitados
    quant = quant + 1#contagem de quantos foram digitados
print(f'Foram digitados  {quant} e a soma entre ele é {soma}')#vai mostrar a quantidade de numero digitado e a soma entra todos eles