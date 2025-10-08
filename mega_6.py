import random

def numeros_aleatorios():
    return random.sample(range(1, 61), 6)

while True:
    print("Gerador de números aleatórios de 1 a 60")
    escolha = input("Digite 1 para gerar a aposta, digite 0 para encerrar: ")
    if escolha == '0':
        print("encerrando!")
        break
    if escolha == '1':
        print(numeros_aleatorios())
    else:
        print("Escolha inválida, tente novamente")

