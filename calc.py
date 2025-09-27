import os

valor1 = 0.0
valor2 = 0.0
resul = 0.0
operando = ""

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')
 

def operacoes():
    global resul, valor1, valor2
    if operando == "+": resul = valor1 + valor2
    elif operando == "-": resul = valor1 - valor2
    elif operando == "*": resul = valor1 * valor2
    elif operando == "/": resul = valor1 / valor2
    elif operando == "**": resul = valor1 ** valor2
    elif operando == "": resul = valor1 * 2  
    else: 
       print ("invalido")
def dobrar():
    global valor2
    if valor2 == "":
        valor2 = 0.0
    else:
        valor2 = float(valor2)


# execução

valor1 = float(input("valor1:"))
operando = input("operador:")
valor2 = input("valor2:")

dobrar()
operacoes()
clear()
print(":",resul, sep="")

valor1 = resul

while True:
    operando = input("operando:")
    valor2 = input("valor2:")
    dobrar()
    operacoes()
    valor1 = resul
    clear()
    print(":",resul)

        
            
    



