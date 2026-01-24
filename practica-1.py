'''
Docstring for practica-1

operación
  de axb utilzando sumas 
  a=3
  b=4
  salida 3+3+3+3=12
  
'''
import os
a=3

b=4

res=a*b


tem=''
#si b es menor res 
while b < res :
    tem+=str(a)+"+"
    b+=2
os.system('cls')  
print(tem+"="+str(res))
    
   
    

