print("Qual processo de conversão deseja realizar?")
print("Escolha a conversão desejada:")
print(" 1- Farenheit para Celsius")
print(" 2 - Celsius para Farenheit ")
print(" 3 - Celsius para Kelvin")
print(" 4 - Kelvin para Celsius")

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

elif valor == 3:

    print("Qual temperatura em Celsius você deseja converter? ")
    temperatura = float(input())
    kelvin = (temperatura + 273.15)
    print("A temperatura em Kelvin é: ", kelvin)

elif valor == 4: 

    print("Qual temperatura em Kelvin você deseja converter? ")
    temperatura = float(input())
    celsius = (temperatura - 273.15)
    print(" A temparatura convertida em Celsius é: ", celsius) 

else:

    print("Digite uma das opçoes!!")