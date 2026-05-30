def calculadora(num1, num2, operacion):

    resultado = 0
    if operacion == "+":
        resultado = num1 + num2
    elif operacion == "-":
        resultado = num1 - num2
    elif operacion == "*":
        resultado = num1 * num2
    elif operacion == "/":
        resultado = num1 / num2

    return resultado


num1 = int(input("Ingresa el primer número: "))
num2 = int(input("Ingresa el segundo número: "))
operacion = input("Ingresa la operación (+, -, *, /): ")

resultado = calculadora(num1, num2, operacion)
print("Resultado:", resultado)

def potencia(base, exponente):
    '''Retorna base elevado al exponente'''
    return base ** exponente

def raiz_cuadrada(numero):
    '''Retorna la raíz cuadrada de un número'''
    return numero ** 0.5