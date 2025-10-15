# Programa combinado: Ejercicio 2 y 3

# --- Ejercicio 2 ---
nombre = input("Por favor, introduce tu nombre: ")
print("¡Bienvenido/a,", nombre + "!")

print("\nAhora calcularemos tu salario bruto.\n")

# --- Ejercicio 3 ---
horas = float(input("Introduzca horas trabajadas: "))
tarifa = float(input("Introduzca tarifa por hora: "))

salario = horas * tarifa

print("\n--------------------------------")
print("Resumen del cálculo")
print("--------------------------------")
print("Nombre:", nombre)
print("Horas trabajadas:", horas)
print("Tarifa por hora:", tarifa)
print("Salario bruto:", salario)
print("--------------------------------")