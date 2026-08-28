from random import randint

maior=0
menor=0

num = [randint(1,10),randint(1,10),randint(1,10),randint(1,10),randint(1,10)]

for n in num:
    print(f' {n} ',end=' ')
print(f'o maior numero sortiado foi {max(num)}')#max() vai pegar o numero mais alto da lista
print(f'o menor numero sortiado foi {min(num)}')#min() vai pegar o numero mais baixo da lista