print("Qual processo de conversão deseja realizar?")
print("Escolha a conversão desejada:")
print(" 1- Farenheit para Celsius")
print(" 2 - Celsius para Farenheit ")
print(" 3 - Celsius para Kelvin")
print(" 4 - Kelvin para Celsius")
print(" 5 - Fahrenheit para Kelvin")
print(" 6 - Kelvin para Fahrenheit ")
print(" 7 - Celsius para ROmer ")
print(" 8 - ROmer para Calsius ")
print(" 9 - Celsius para Newton")
print(" 10 - Newton para Celsius ")
print(" 11 - Celsius para Delisle ")
print(" 12 - Delisle para Celsius")
print(" 13 - Celsius para Reaumur ")
print(" 14 - Reaumur para Celsius ")
print(" 15 - Celsius para Rankine")
print(" 16 - Rankine para Celsius ")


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

elif valor == 5: 
    print("Qual temperatura em Fahrenheit você deseja converter?")
    temperatura = float(input())
    kelvin = ((temperatura - 32) * 5/9 + 273.15)
    print("A temperatura em Kelvin é: ", kelvin)

elif valor == 6:
    print("Qual temperatura em Kelvin você deseja converter? ")
    temperatura = float(input())
    fahrenheit = ((temperatura - 273.15) * 9/5 +32)
    print("A temperatura em Fahrenheit é: ", fahrenheit) 

elif valor == 7: 
    print("Qual temperatura em Celsius você deseja converter? ")
    temperatura = float(input())
    romer = ((temperatura  * 21/40)+ 7.5)
    print("A temperatura em ROmer é: ", romer)

elif valor == 8: 
    print("Qual temperatura em ROmer você deseja converter? ")
    temperatura = float(input())
    celsius = ((temperatura - 7.5) * 40/21)
    print("A temparatura em Celsius é: ", celsius )

elif valor == 9: 
    print("Qual temperatura em Celsius você deseja converter? ")
    temperatura = float(input())
    newton = ((temperatura * 0.33))
    print("A temperatura em Newton é: ", newton )

elif valor ==10: 
    print("Qual temperatura em Newton você deseja converter? ")
    temperatura= float(input())
    celsius = ((temperatura * 100/33))
    print("A temperatura em Celsius é: ", celsius )

elif valor == 11: 
    print("Qual temperatura em Celsius você deseja converter? ")
    temperatura = float(input())
    delisle = ((100 - temperatura) * 1.5)
    print("A temperatura em Delisle é: ", delisle )

elif valor ==12: 
    print("Qual temperatura em Delisle você deseja converter? ")
    temperatura= float(input())
    celsius = (100-(temperatura * 2/3))
    print("A temperatura em Celsius é: ", celsius )

elif valor == 13: 
    print("Qual temperatura em Celsius você deseja converter? ")
    temperatura = float(input())
    reaumur = ((temperatura * 0.8))
    print("A temperatura em Delisle é: ", reaumur  )

elif valor ==14: 
    print("Qual temperatura em Reaumur você deseja converter? ")
    temperatura= float(input())
    celsius = ((temperatura * 1.25))
    print("A temperatura em Celsius é: ", celsius )

elif valor == 15: 
    print("Qual temperatura em Celsius você deseja converter? ")
    temperatura = float(input())
    rankine = ((temperatura * 9/5) + 491.67)
    print("A temperatura em Rankine é: ", rankine)

elif valor ==16: 
    print("Qual temperatura em rankine você deseja converter? ")
    temperatura= float(input())
    celsius = ((temperatura - 491.67) * 5/9)
    print("A temperatura em Celsius é: ", celsius )


else:

    print("Digite uma das opçoes!!")