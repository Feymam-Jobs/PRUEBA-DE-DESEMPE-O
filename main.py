# Importación del módulo json (aunque no se usa directamente en este fragmento)
import json
# Importación de las funciones lógicas desde el archivo externo llamado 'prueba'
from prueba import registerStudent, consultarStudent, seachStudent, updateStudent, deleteStudent

# Inicialización de una lista vacía global para almacenar los diccionarios de estudiantes
registers = []

# Definición de la función principal que controla la interfaz de usuario
def Menu():
    # Inicio de un bucle infinito para mantener el programa activo hasta que el usuario decida salir
    while True:
        # Impresión del encabezado y las opciones disponibles en la consola
        print("\n====================== BIENVENIDO ===============================")
        print("1. Register estudiante")
        print("2. Listener Student")
        print("3. Search Student")
        print("4. Update student")
        print("5. Delete Student")
        print("6. Exit programs")

        # Captura de la entrada del usuario para elegir una acción del menú
        opcion = input("\nPor favor ingrese una opcion para continuar: ")

        # Lógica para la opción 1: Registro de un nuevo estudiante
        if opcion == "1":
            # Captura y conversión a entero del ID del estudiante
            id_st = int(input("Por favor ingrese el ID: "))
            # Captura del nombre como cadena de texto
            nombre = input("Por favor ingrese el Nombre: ")
            # Captura y conversión a entero de la edad
            ageStudent = int(input("Por favor ingrese el Edad: "))
            # Captura del programa académico
            programStudent = input("Por favor ingrese el programa: ")
            # Captura del estado actual del estudiante
            status = input("Por fovor ingrese el estado (Inactive/Active): ")
            # Llamada a la función externa para guardar los datos en la lista 'registers'
            registerStudent(registers, id_st, nombre, ageStudent, programStudent, status)

        # Lógica para la opción 2: Consultar todos los registros
        elif opcion == "2":
            # Llama a la función que recorre e imprime la lista de estudiantes
            consultarStudent(registers) 

        # Lógica para la opción 3: Búsqueda filtrada
        elif opcion == "3":
            # Pregunta al usuario bajo qué parámetro desea buscar
            criterio = input("Buscar por (id/nombre): ")
            # Captura el valor específico a buscar
            valor = input("Valor a buscar: ")
            # Si el criterio es 'id', convierte el valor a entero para que coincida con el tipo de dato
            if criterio == "id":
                valor = int(valor)
            # Ejecuta la función de búsqueda con los parámetros definidos
            seachStudent(registers, criterio, valor)

        # Lógica para la opción 4: Actualización de datos existentes
        elif opcion == "4":
            # Solicita el ID del estudiante que se desea modificar
            id_est = int(input("ID del estudiante a actualizar: "))
            # Pregunta qué atributo específico se va a cambiar
            campo = input("Campo a actualizar (nombre/edad/curso/status): ")
            # Captura el nuevo dato
            valor = input("Nuevo valor: ")
            # Llama a la función de actualizar usando el desempaquetado de diccionarios (**kwargs)
            updateStudent(registers, id_est, **{campo: valor})

        # Lógica para la opción 5: Eliminación de un registro
        elif opcion == "5":
            # Solicita el ID del estudiante para proceder a borrarlo
            id_est = int(input("ID del estudiante a eliminar: "))
            # Ejecuta la función de borrado sobre la lista principal
            deleteStudent(registers, id_est)

        # Lógica para la opción 6: Finalización del programa
        elif opcion == "6":
            print("Saliendo del programa...")
            # Rompe el bucle 'while True' para terminar la ejecución
            break 

        # Manejo de entradas no contempladas en el menú
        else:
            print("Opción no válida")

# Punto de entrada estándar de Python para ejecutar la función Menu()
if __name__ == "__main__":
    Menu()

