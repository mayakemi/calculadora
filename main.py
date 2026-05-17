numero1 = float(input("Digite o primeiro número:"))
numero2 = float(input("Digite o segundo número:"))



print("Escolha a operação:")
print("1 - Somar")
print("2 - Subtrair")
print("3 - Multiplicar")
print("4 - Dividir")
print("5 - Sair")

operacao = int(input("Digite o número da operação desejada:"))

if operacao == 1:
    resultado = numero1 + numero2
    print("O resultado da soma é:", resultado)
elif operacao == 2:
    resultado = numero1 - numero2
    print("O resultado da subtração é:", resultado)
elif operacao == 3:
    resultado = numero1 * numero2
    print("O resultado da multiplicação é:", resultado)
elif operacao == 4:
    if numero2 != 0:
        resultado = numero1 / numero2
        print("O resultado da divisão é:", resultado)
    else:
        print("Erro! Divisão por zero não é permitida.")
elif operacao == 5:
    print("Saindo...")
else:
    print("Operação inválida!")