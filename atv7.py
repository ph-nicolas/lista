valor = int(input("Digite o valor: "))

cedulas = [100, 50, 20, 10, 5, 2, 1]

for cedula in cedulas:
    quantidade = valor // cedula
    valor %= cedula
    print(f"{quantidade} nota(s) de R${cedula}")