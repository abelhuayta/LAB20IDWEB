salario_neto= int(input("Ingrese su salario neto mensual: "))
salario_base= int(input("Ingrese su salario base mensual: "))   
horas_extras= int(input("Ingrese la cantidad de horas extras trabajadas en el mes: "))  
pago_hora_extra= int(input("Ingrese el pago por hora extra: "))
bono= int(input("Ingrese el monto del bono mensual: "))
afp= float(input("Ingrese el porcentaje de descuento por AFP: "))
salud= float(input("Ingrese el porcentaje de descuento por Salud: "))

salario_neto = salario_base + (horas_extras * pago_hora_extra) + bono - (salario_base * afp/100) - (salario_base * salud/100) 
salario_bruto = salario_base + (horas_extras * pago_hora_extra) + bono
descuentos = (salario_base * afp/100) + (salario_base * salud/100)
  
print("El salario neto mensual es: ", salario_neto)
print("El salario bruto mensual es: ", salario_bruto)
print("El total de descuentos mensuales es: ", descuentos)