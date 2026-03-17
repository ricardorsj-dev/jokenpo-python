from random import randint
from time import sleep

itens = ('PEDRA', 'TESOURA', 'PAPEL')

placar_jogador = 0
placar_computador = 0

print('==== JOGO DE JOKENPÔ ====')

while True:

    computador = randint(0, 2)

    print('''Suas opções:
[0] PEDRA
[1] TESOURA
[2] PAPEL''')

    jogador = int(input('Qual sua jogada? '))


    print('JO')
    sleep(1)
    print('KEN')
    sleep(1)
    print('PÔ')
    sleep(1)



    print('Computador jogou {}.'.format(itens[computador]))
    print('Jogador jogou {}.'.format(itens[jogador]))



    if computador == jogador:
        print('EMPATE')
    elif (jogador == 0 and computador == 1) or (jogador == 1 and computador == 2) or (jogador == 2 and computador == 0):
        print('VOCÊ VENCEU!')
        placar_jogador += 1
    else:
        print('COMPUTADOR VENCEU!')
        placar_computador += 1

    print(f'\nPLACAR')
    print(f'Jogador: {placar_jogador}')
    print(f'Computador: {placar_computador}')

    continuar = input('\nQuer jogar novamente? (s/n): ').lower()

    if continuar != 's':
        break
print('\nObrigado por jogar.')

