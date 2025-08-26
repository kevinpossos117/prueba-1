hola=input("ingresa un numero del 1 al 10:")
print(hola)

def multiplicar_numeros():
	num1=int(input("ingrese el primer numero:"))
	num2=int(input("ingrese el segundo numero:"))
	mult= num1 * num2 
	print(mult)
multiplicar_numeros

def tabla_de_mult():
	hola= input("ingresa el numero de el numero del que quieres la tabla:")
	tabla= range(1,10)* hola
	print(tabla)
tabla_de_mult()