# Definición de clases para el diagrama de objetos

class Persona:
    def __init__(self, nombre, apellido, apellido_de_soltera=None):
        self.nombre = nombre
        self.apellido = apellido
        self.apellido_de_soltera = apellido_de_soltera
        self.pareja = None
        self.hijos = []

    def casar_con(self, otra_persona):
        self.pareja = otra_persona
        otra_persona.pareja = self

    def agregar_hijo(self, hijo):
        self.hijos.append(hijo)

# Crear objetos según el texto

# Padres
carlos = Persona("Carlos", "Windsor")
diana = Persona("Diana", "de Gales", apellido_de_soltera="Spencer")
carlos.casar_con(diana)

# Hijo
guillermo = Persona("Guillermo", "Windsor")
carlos.agregar_hijo(guillermo)
diana.agregar_hijo(guillermo)

# Esposa de Guillermo
kate = Persona("Kate", "Windsor", apellido_de_soltera="Middleton")
guillermo.casar_con(kate)

# Mostrar relaciones
def mostrar_familia(persona):
    print(f"{persona.nombre} {persona.apellido}", end="")
    if persona.apellido_de_soltera:
        print(f" (nacida {persona.apellido_de_soltera})", end="")
    print()
    if persona.pareja:
        print(f"  Casado/a con: {persona.pareja.nombre} {persona.pareja.apellido}")
    if persona.hijos:
        print("  Hijos:")
        for hijo in persona.hijos:
            print(f"    - {hijo.nombre} {hijo.apellido}")

# Ejemplo de uso:
mostrar_familia(carlos)
mostrar_familia(diana)
mostrar_familia(guillermo)
mostrar_familia(kate)