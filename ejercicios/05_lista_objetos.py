class Persona:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def es_mayor_de_edad(self):
        return self.edad >= 18


def obtener_mayor_edad(lista_personas):
    if not lista_personas:
        return None
    mayor = lista_personas[0]
    for p in lista_personas[1:]:
        if p.edad > mayor.edad:
            mayor = p
    return mayor



estudiantes = [
    Persona("Valeria", 17, "Sistemas"),
    Persona("Diego", 20, "Medicina"),
    Persona("Camila", 22, "Sistemas"),
    Persona("Andrés", 19, "Economía"),
]


print("Lista de estudiantes:")
for est in estudiantes:
    print(f"- {est.nombre}")


mayores = 0
for est in estudiantes:
    if est.es_mayor_de_edad():
        mayores += 1
print(f"\nCantidad de mayores de edad: {mayores}")


carrera_objetivo = "Sistemas"
filtrados = [est for est in estudiantes if est.carrera == carrera_objetivo]
print(f"Estudiantes de {carrera_objetivo}: {[est.nombre for est in filtrados]}")


if len(estudiantes) > 0:
    suma_edades = sum(est.edad for est in estudiantes)
    promedio = suma_edades / len(estudiantes)
else:
    promedio = 0.0
print(f"Promedio de edad: {promedio:.2f}")


persona_mayor = obtener_mayor_edad(estudiantes)
if persona_mayor:
    print(f"Persona de mayor edad: {persona_mayor.nombre} ({persona_mayor.edad} años)")