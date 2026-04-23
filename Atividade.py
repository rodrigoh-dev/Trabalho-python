encerrar = 0

while encerrar == 0:
    print('-----------------------------')
    print('- UNIVILLE Internet Banking -')
    print('1. Acessar')
    print('2. Encerrar')
    print('-----------------------------')
    opcaoDesejada = int(input('Digite a opção Desejada: '))
    encerrar2 = 0
    saldo = 193.94
    limite = 100.00
    limiteTentativas = 3

    if opcaoDesejada == 1:
        while limiteTentativas > 0:
            print('-----------------------------------')
            print('- LOGIN UNIVILLE Internet Banking -')
            print('colinha: usuário = usuario1 , senha = 12345')
            usuario = input('Digite o seu usuário: ')
            senha = input('Digite a sua senha: ')
            if usuario == 'usuario1' and senha == '12345':
                print('-------------------------------')
                print('- LOGIN REALIZADO COM SUCESSO -')
                while encerrar2 == 0:
                    print('-------------------------------')
                    print('- UNIVILLE Internet Banking -')
                    print('1. Consultar Saldo')
                    print('2. Realizar Saque')
                    print('3. Realizar Depósito')
                    print('4. Consultar limite')
                    print('5. Encerrar')
                    opcaoFuncoes = int(input('Digite a Função Desejada: '))
                    if opcaoFuncoes == 1:
                        print('-----------------------------------')
                        print(f'Saldo R$: {saldo}')
                    elif opcaoFuncoes == 2:
                        print('-----------------------------------')
                        saque = float(input('Digite o valor do saque R$: '))
                        if saque < saldo and saque > 0:
                            saldo = saldo - saque
                            print('-----------------------------------')
                            print('Saque Realizado')
                            print(f'Saldo Atualizado R$: {saldo}')
                        elif saque < 0:
                            print('-----------------------------------')
                            print('Valor inválido.')
                        else:
                            print('-----------------------------------')
                            print('Saldo insuficiente.')
                    elif opcaoFuncoes == 3:
                        print('-----------------------------------')
                        deposito = float(input('Digite o valor do depósito R$: '))
                        if deposito < 0:
                            print('-----------------------------------')
                            print('Valor inválido.')
                        else:
                            print('-----------------------------------')
                            saldo = saldo + deposito
                            print('Depósito Realizado')
                            print(f'Saldo Atualizado R$: {saldo}')
                    elif opcaoFuncoes == 4:
                        print('-----------------------------------')
                        print(f'Saldo R$: {saldo}')
                        print(f'Limite da Conta R$: {limite}')
                    elif opcaoFuncoes == 5:
                        encerrar2 = +1
                        print('-----------------------------------')
                        print('Sessão encerrada.')
                        print('-----------------------------------')
                    else:
                        print('-----------------------------------')
                        print('Opção Inválida.')
                else:
                    print('')
                break
            else:
                limiteTentativas = limiteTentativas - 1
                print('-----------------------------------')
                print('Usuário ou Senha Inválidos.')
                print(f'Você tem mais {limiteTentativas} tentativas')
    elif opcaoDesejada == 2:
        encerrar = +1
        print('-----------------------------------')
        print('Sessão encerrada.')
        print('-----------------------------------')
    else:
        print('-----------------------------------')
        print('Opção Inválida.')