nums= 'zero','um','dois','tres','quatro','cinco','seis','sete','oito','nove','dez'

while True:
    num = int(input('digite um numero de [0/10]: '))
    print(f'{nums[num]}')
    if 0 <= num <= 20:
        break
    print('tente novamente,',end=' ')
    