print("Qual processo de conversão deseja realizar?")
print("Digite 1 para converter para Celsius ou 2 para converter para Fahrenheit")

valor = float(input())

if valor == 1:

    print("Qual temperatura em Fahrenheit você deseja converter?")
    temperatura = float(input())
    celsius = ((temperatura - 32) * 5) / 9
    print("A temperatura convertida em Celsius é ", celsius)

elif valor == 2:

    print("Qual temperatura em Celsius você deseja converter?")
    temperatura = float(input())
    fahrenheit = ((temperatura * 9) / 5 + 32)
    print("A temperatura convertida em fahrenheit é", fahrenheit)

else:

    print("Digite uma das opçoes!!")