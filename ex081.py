import random
valores_dado = []
for i in range(0,4):
    dado = random.randrange(0,6)
    valores_dado.append(dado)
    print(f'jogador {i + 1} tirou {valores_dado[i]} no dado')


