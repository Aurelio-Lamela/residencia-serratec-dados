# 1)Analise a tupla
# numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)
# Faça um programa que informe:
# Quantidade de elementos:
# Maior número:
# Menor número:
# Soma:
# Média:
# Quantidade de pares:
# Quantidade de ímpares:
# Quantidade de números maiores que 20:
# Quantidade de números menores que 10:







numeros = (12,7,25,8,42,15,30,3,18,21)
print(f"Quantidade de elementos: {len(numeros)}")
print(f"Maior número: {max(numeros)}")
print(f"Menor número: {min(numeros)}")
print(f"Soma: {sum(numeros)}")
print(f"Média: {sum(numeros)/len(numeros)}")
print(f"Quantidade de pares: {len([n for n in numeros if n % 2 == 0])}")
print(f"Quantidade de ímpares: {len([n for n in numeros if n % 2 != 0])}")
print(f"Quantidade de números maiores que 20: {len([n for n in numeros if n > 20])}")
print(f"Quantidade de números menores que 10: {len([n for n in numeros if n < 10])}")
