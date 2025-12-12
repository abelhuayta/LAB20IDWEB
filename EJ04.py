salario_mes= int(input("Ingrese su salario mensual: ")) 
aguinaldo= salario_mes*2
salario_anual= (salario_mes*12) + aguinaldo 

descuento1=0
descuento2=0
descuento3=0

if salario_anual >20000 :
    descuento1 = (salario_anual-20000) * 0.10

if salario_anual >50000 :       
    descuento2 = (salario_anual-50000) * 0.20

if salario_anual >100000:
    descuento3 = (salario_anual-100000) * 0.30

tasa_efectiva = (descuento1 + descuento2 + descuento3) / salario_mes * 100
salario_neto = salario_anual - (descuento1 + descuento2 + descuento3) 

print("El descuento por tramo 1 es: ", descuento1)
print("El descuento por tramo 2 es: ", descuento2)
print("El descuento por tramo 3 es: ", descuento3)

print("El salario neto anual es: ", salario_neto)
print("El descuento aplicado es: ", descuento1 + descuento2 + descuento3)
print("La tasa efectiva de descuento es: ", tasa_efectiva, "%")