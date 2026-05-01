""" def soma(n1,n2):
    return n1 + n2

def subtracao(n1,n2): 
    return n1 - n2

def multiplicacao(n1,n2):
    return n1 * n2

def divisao(n1,n2):
    return n1 / n2


n1 = float(input('Informe o primeiro número: '))
n2 = float(input('Informe o segundo número: '))

print('\n////// MENÚ DE OPÇÕES //////\n[1] - Soma\n[2] - Subtração\n[3] - Multiplicação\n[4] - Divisão')
opcao = int(input('Escolha uma opção: '))

match opcao:
    case 1:
        resposta = soma(n1,n2)
    case 2: 
        resposta = subtracao(n1,n2)
    case 3:
        resposta = multiplicacao(n1,n2)
    case 4: 
        resposta = divisao(n1,n2)
    case _:
        resposta = 'Opção Inválida.'

print(f'Resultado: {resposta}') """
import random
import os
from auxiliar.operacoesarit import soma, subtracao, multiplicacao, divisao



#n1 = float(input('Informe o primeiro número: '))
#n2 = float(input('Informe o segundo número: '))

os.system('cls') #limpa o terminal de tudo o que foi feito antes
n1 = random.randint(10,100)
n2 = random.randint(1,9)
print(n1,n2)

print('\n////// MENÚ DE OPÇÕES //////\n[1] - Soma\n[2] - Subtração\n[3] - Multiplicação\n[4] - Divisão')
opcao = int(input('Escolha uma opção: '))

match opcao:
    case 1:
        resposta = soma(n1,n2)
    case 2: 
        resposta = subtracao(n1,n2)
    case 3:
        resposta = multiplicacao(n1,n2)
    case 4: 
        resposta = divisao(n1,n2)
    case _:
        resposta = 'Opção Inválida.'

print(f'Resultado: {resposta}')
