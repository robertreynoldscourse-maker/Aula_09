from auxiliar.operacoes import dobro, triplo, quadrado, metade

n = int(input('Informe um número: '))

print('\n////// MENÚ DE OPÇÕES //////\n[1] - Dobro\n[2] - Triplo\n[3] - Quadrado\n[4] - Metade')
opcao = int(input('Escolha uma opção: '))

match opcao:
    case 1:
        resposta = dobro(n)
    case 2: 
        resposta = triplo(n)
    case 3:
        resposta = quadrado(n)
    case 4: 
        resposta = metade(n)
    case _:
        resposta = 'Opção Inválida.'

print(f'Resultado: {resposta}')