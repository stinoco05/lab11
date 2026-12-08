class Persona:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad if edad >= 0 else 0
        self.carrera = carrera

    def presentarse(self):
        return f"Hola, soy {self.nombre}, tengo {self.edad} años y estudio {self.carrera}."

    def cumplir_anios(self):
        self.edad += 1

    def es_mayor_de_edad(self):
        return self.edad >= 18



persona_1 = Persona("Sofía", 17, "Ingeniería en Informática")
persona_2 = Persona("Mateo", 21, "Arquitectura")

print(persona_1.presentarse())
print(persona_2.presentarse())


print(f"\n¿{persona_1.nombre} es mayor de edad con {persona_1.edad}?: {persona_1.es_mayor_de_edad()}")
persona_1.cumplir_anios()
print(f"Después de cumplir años ({persona_1.edad}): {persona_1.es_mayor_de_edad()}")


persona_invalida = Persona("Lucas", -4, "Derecho")
print(f"\nEdad asignada tras ingresar -4: {persona_invalida.edad}")