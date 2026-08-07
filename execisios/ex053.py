n = int(input('quantos termos voce quer mostra?: ')) 
t=0
t2=1
print('--'*10)
cont = 3
print(f'{t} -> {t2}', end='->')
while cont <= n:
    t3 =t +t2
    print(f'{t3}', end ='->')
    t=t2
    t2=t3
    cont += 1
print('--'*10)
