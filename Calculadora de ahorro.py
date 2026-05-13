print("Project 2: Calculadora de ahorro")
# ¿Qué datos tengo? (inputs)
# - ingreso mensual
# - gasto mensual
# - meta de ahorro (cuánto quiere juntar)

# ¿Qué quiero obtener? (output)
# - cuánto ahorra por mes (ingreso - gasto)
# - porcentaje que representa ese ahorro del ingreso
# - cuántos meses necesita para llegar a la meta

# ¿Qué pasos necesito?
# 1. Pedir los 3 inputs al usuario
# 2. Calcular ahorro = ingreso - gasto
# 3. Calcular porcentaje = (ahorro / ingreso) * 100
# 4. Calcular meses = meta / ahorro
# 5. Mostrar los 3 resultados

ingreso_mensual = float(input("¿Cuál es el ingreso mensual? "))
gasto_mensual = float(input("¿Cuál es el gasto mensual? "))
meta_de_ahorro = float(input("¿Cuál es la cantidad meta que quieres ahorrar? "))

ahorro = (ingreso_mensual) - (gasto_mensual)

if ahorro <= 0:
    print("No estás ahorrando, ¡Reduce tus gastos!")
else:
    porcentaje = (ahorro / ingreso_mensual) * 100
    meses_totales = meta_de_ahorro / ahorro
    años = int(meses_totales / 12)
    meses_restantes = int(meses_totales % 12)
    días = (meses_totales % 1) * 30
    print(f"El ahorro por mes es de: {ahorro:.2f}")
    print(f"El porcentaje que se ahorra es de: {porcentaje:.2f}")
    print(f"Lograrás tu meta en: {años} {'año' if años == 1 else 'años'}, {meses_restantes} {'mes' if meses_restantes == 1 else 'meses'} y {int(días)} {'día' if int(días) == 1 else 'días'}")