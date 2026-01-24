'''
Docstring for practica-2

 crea un programa tenga un menu con las siguientes opciones 
 1.suma
 2 resta
 3.multiplicación
 5.division
 6.salir 
 cada función  diferente 
'''


import os

def limpiartexto():
 os.system('pause')
 os.system('cls')

def suma():
    entradaN1=int(input("dame el primer valor: "))
    entradaN2=int(input("dame el segundo valor: "))
    
    res = entradaN1+entradaN2
    
    print("Suma total\n {}+{}={}".format(entradaN1,entradaN2,res))

def resta():
    entradaN1=int(input("dame el primer valor: "))
    entradaN2=int(input("dame el segundo valor: "))
    
    res = entradaN1-entradaN2
    
    print("Resta total\n {}-{}={}".format(entradaN1,entradaN2,res))


def multiplicador():
    entradaN1=int(input("dame el primer valor: "))
    entradaN2=int(input("dame el segundo valor: "))
    
    res = entradaN1-entradaN2
    
    print("La multiplación total\n {}*{}={}".format(entradaN1,entradaN2,res))

def division():
    entradaN1=float(input("dame el primer valor: "))
    entradaN2=float(input("dame el segundo valor: "))
 
    if entradaN2 == 0:
            print("¡Error! El divisor no puede ser cero.")
    else:
        res= entradaN1/entradaN2        
        print("La divisón total\n {}*{}={}".format(entradaN1,entradaN2,res)) 
def menu():
        while True:
            print("1. Suma")
            print("2. Resta")
            print("3. Multiplicación")
            print("4. División")
            print("5. Salir")

            selection = int(input("Elige una opción: "))

            if selection == 1:
                limpiartexto()
                suma()
            elif selection == 2:
                limpiartexto()
                resta()
            elif selection == 3:
                limpiartexto()
                multiplicador()
            elif selection == 4:
                limpiartexto()
                division()
            elif selection == 5:
                print("Saliendo del programa...")
            
                break
            else:
                print("Valor no válido")
limpiartexto()
menu()
