numero1 = float(input("Digite o primeiro numero: "))
numero2 = float(input("Digite o segundo numero: "))

operacao = input("Digite a operação (+, -, *, /): ")

if operacao == "+":
    resultado = numero1 + numero2
    print("Resultado:", resultado)
elif operacao == "-":
    resultado = numero1 - numero2
    print("Resultado:", resultado)
elif operacao == "*":
    resultado = numero1 * numero2
    print("Resultado:", resultado)
elif operacao == "/":
    if numero2 == 0:
        print("Erro: Divisão por zero!")
    else:
        resultado = numero1 / numero2
        print("Resultado:", resultado)

else:
    print("Operação inválida! Use +, -, * ou /")
