def tabela1():#lista tabelada com números e itens de cores distintas.
    lista = ['ver pessoas cadastradas','cadastrar pessoas', 'sair do sistema']
    print('-'*42)
    print('MENU PRINCIPAL'.center(42))
    print('-'*42)
    for c, item in enumerate(lista):
        print(f'\033[33m{c+1}\033[m - \033[34m{item}\033[m')
    print('-'*42)
    

def tabela2(str):#deixa qualquer conteudo centralizado em forma de tabela
    print('-'*42)
    print(str.center(42))
    print('-'*42)
    print()


def menu ():#Mostra o menu, analisa e valida a opção recebida, por fim mostra ou adiciona dados ao arquivo
    from time import sleep
    while True:
        tabela1()
        sleep(0.5)
        g = leiaint('\033[33mSua opção:\033[m ')
        if  g < 1 or g > 3:
            print('\033[31mERRO: escolha uma opção válida.\033[m')
            sleep(1)
            continue
        elif g == 1 or g == 2:
            sleep(0.5)
            import os 
            #faz o arquivo sempre ser lido ou criado dentro da pasta atual(ex115)
            ARQUIVO = os.path.join(os.path.dirname(__file__), 'arquivo.txt')

            if g == 1:#ler o arquivo caso ja exista e se não existir cria um novo
                tabela2('PESSOAS CADASTRADAS')
                try:
                    with open(ARQUIVO, 'r') as f:
                        conteudo = f.read()
                        print(conteudo)
                except FileNotFoundError:
                    with open(ARQUIVO, 'w') as f:
                        f.write('')
                
            elif g == 2:#adiciona dados ao arquivo
                tabela2('NOVO CADASTRO')
                with open(ARQUIVO, 'a') as f:
                    nome = input('Nome: ')
                    if nome == '':
                        nome = 'desconhecido'
                    idade = leiaint('Idade: ')
                    f.write(f'{nome:<20}        {idade:>11} anos\n')
                sleep(0.5)
                print('cadastrado(a).')
                print()
            sleep(1)

        elif g == 3:#sai do programa 
            sleep(0.5)
            tabela2('Finishing...')
            sleep(1.2)
            break
            

def leiaint(n):
    num = input(n)
    while True:
        if num.isnumeric():
            num = int(num)
            break
        else:
            print('\033[31mERRO: Digite um número inteiro válido.\033[m')
            num = input(n)
    return num



    

