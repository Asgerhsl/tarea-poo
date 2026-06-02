class Persona:
    def __init__(self, nombre, contacto):
        self._nombre = nombre
        self._contacto = contacto
    def get_nombre(self):
        return self._nombre
class Estudiante(Persona):
    def __init__(self, nombre, curso, notas, apoderado, contacto_ap, faltas, pos, neg):
        super().__init__(nombre, contacto_ap)
        self.__curso = curso
        self.__notas = notas
        self.apoderado = apoderado
        self.faltas = faltas
        self.anotaciones_pos = pos
        self.anotaciones_neg = neg
    def get_curso(self):
        return self.__curso
    def calcular_promedio(self):
        if not self.__notas:
            return 0.0
        return sum(self.__notas) / len(self.__notas)
    def evaluar_riesgo(self):
        promedio = self.calcular_promedio()
        riesgo_notas = promedio < 4.0
        riesgo_asistencia = self.faltas > 15
        riesgo_conducta = self.anotaciones_neg > 3


        if riesgo_notas and (riesgo_asistencia or riesgo_conducta):
            return "Alerta: Riesgo (Académico y Conductual/Asistencia)."
        elif riesgo_notas:
            return "Advertencia: Riesgo Académico (Promedio bajo 4.0)."
        elif riesgo_asistencia:
            return "Advertencia: Riesgo por Inasistencia (Supera límite de faltas)."
        elif riesgo_conducta:
            return "Advertencia: Riesgo Conductual (Exceso de anotaciones negativas)."
        else:
            return "Estado: Estudiante en situación regular (Sin riesgo)."


    def mostrar_ficha(self):
        print("-" * 40)
        print(f"FICHA DEL ESTUDIANTE: {self._nombre}")
        print(f"Curso: {self.__curso}")
        print(f"Promedio Final: {self.calcular_promedio():.2f}")
        print(f"Apoderado: {self.apoderado} | Contacto: {self._contacto}")
        print(f"Faltas: {self.faltas} | Anot. (+): {self.anotaciones_pos} | Anot. (-): {self.anotaciones_neg}")
        print(f"DIAGNÓSTICO: {self.evaluar_riesgo()}")
        print("-" * 40)


class SistemaEscolar:
    def __init__(self):
        self.estudiantes = []


    def registrar_estudiante(self):
        print("\n--- INGRESO DE DATOS ---")
        try:
            nombre = input("Nombre completo del estudiante: ").strip()
            curso = input("Curso: ").strip()
           
            # Manejo de notas como lista de floats
            notas_str = input("Ingrese notas separadas por espacios (ej: 5.5 6.0 4.2): ")
            notas = [float(n) for n in notas_str.split()]
           
            apoderado = input("Nombre del apoderado: ")
            contacto = input("Teléfono/Correo del apoderado: ")
            faltas = int(input("Cantidad de faltas: "))
            pos = int(input("Anotaciones positivas: "))
            neg = int(input("Anotaciones negativas: "))


            nuevo_estudiante = Estudiante(nombre, curso, notas, apoderado, contacto, faltas, pos, neg)
            self.estudiantes.append(nuevo_estudiante)
            print("\n¡Estudiante registrado correctamente!")
        except ValueError:
            print("\nError: Ingrese valores numéricos válidos para notas, faltas y anotaciones.")


    def buscar_estudiante(self):
        if not self.estudiantes:
            print("\nNo hay estudiantes registrados en el sistema.")
            return


        print("\n--- BÚSQUEDA PRECISA ---")
        nombre_b = input("Ingrese nombre completo: ").lower().strip()
        curso_b = input("Ingrese curso: ").lower().strip()
       
        encontrado = False
        for est in self.estudiantes:
            if est.get_nombre().lower() == nombre_b and est.get_curso().lower() == curso_b:
                est.mostrar_ficha()
                encontrado = True
                break
       
        if not encontrado:
            print("\nNo se encontró ningún estudiante con esos datos exactos.")


def menu():
    sistema = SistemaEscolar()
   
    while True:
        print("\nFicha del estiante")
        print("1. Registrar Estudiante")
        print("2. Buscar Estudiante (Análisis de Riesgo)")
        print("3. Salir")
       
        opcion = input("Seleccione una opción (1-3): ")


        if opcion == "1":
            sistema.registrar_estudiante()
        elif opcion == "2":
            sistema.buscar_estudiante()
        elif opcion == "3":
            print("Saliendo del sistema... ¡Hasta pronto!")
            break
        else:
            print("Opción no válida, intente nuevamente.")


if __name__ == "__main__":
    menu()