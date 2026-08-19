from time import sleep

quant = cont = 0

print('''Programa de tabuada com repetição 
[AVISO]
esse programa não aceita numeros negativos bom uso gera bons resultados''')

while True:#enquanto for verdade
    n = int(input('Digite um valor[0 para terminar]: '))#pergunta a base da tabuada
    if n < 0:#se o numero for negativo
        print('[Digite novamente]')#pedir para digitar novamente
    else:#se não
        for cont in range (0,10):#enquato o contador nao chegar a 10
            div= n * cont#divisão
            sleep(1)#deley
            print(f'{n}X{cont}={div}')#mostra tabuada
    if n == 0:#se a base for igual a 0
        break#parar
    quant += 1#contador de quantas vezes fez a repetição
print(f'foram exibida {quant} tabuadas')#mostra para o usuario