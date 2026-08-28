nome= str(input('Digite seu login: '))
emeil= input('Digite seu emeil: ')
senha= int(input('Digite sua senha(somente numeros): '))

while True:
    dados=[nome,emeil,senha]
    login=str(input('Login: '))
    passeword=input('senha: ')
    
    if login == nome and passeword == senha:
        print('login feito com sucesso')
        print(f'''Bem-Vindo ,Sr.{nome}
            o dado do senhor esta a baixo
            emeil= {emeil} 
            nome= {nome}
            senha= sua senha tem {len(senha)} e começa com {senha[0]}''')
    elif passeword != senha and login != nome:
        print('login ou senha incorreta')
    else:
        break
print('obrigado por acessar!')
