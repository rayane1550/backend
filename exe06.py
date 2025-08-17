positivos = 0

for i in range(1, 11):
    num = int(input("Digite o número %d: " % i))
    if num > 0:
        positivos += 1

print("Você digitou", positivos, "números positivos.")


