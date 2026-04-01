# Prueba de Desempeño – Módulo 1 Python

## Descripción del proyecto


*Sistema de Gestión de Estudiantes con Persistencia de Datos*

### Caso de uso (Épica):

*Como asistente administrativo de una institución educativa, necesitas desarrollar un sistema
sencillo que permita gestionar la información básica de los estudiantes. El sistema debe
permitir registrar, consultar, actualizar y eliminar estudiantes, así como almacenar la
información de manera estructurada para su posterior uso.*

## Requisitos Funcionales

### 1. Gestión de estudiantes
 
El sistema debe permitir:

• Registrar nuevos estudiantes.

• Consultar la lista de estudiantes.

• Buscar un estudiante por algún criterio (ej. ID o nombre).

• Actualizar la información de un estudiante.

• Eliminar estudiantes.

Cada estudiante debe contener como mínimo los siguientes datos:

• ID (identificador único)

• Nombre

• Edad

• Curso o programa

• Estado (activo/inactivo)
 
## 2. Almacenamiento en estructuras de datos

*La información se almacena utilizando estructuras de datos en memoria, tales
como*

• Listas

• Diccionarios

• Tuplas

## 3. Diseño modular con funciones

• Cada funcionalidad se encapsulada en funciones.

• Se retorna funciones con parametros. 

## 4. Interacción por consola

• El programa debe ejecutarse en consola.

• Incluiye un menú interactivo que permite al usuario seleccionar las diferentes opciones.

## Pasos para clonar el repositorio 





# Sistema de Gestión de Estudiantes - Menú Principal

Este archivo contiene la lógica de la interfaz de usuario para interactuar con el sistema de registros de estudiantes.


# Código Comentado del Sistema de Gestión

A continuación, se presenta el código del programa de manera detallado del archivo main.py el cual maneja el menu:

```python
# Documentación Técnica: Sistema de Gestión de Estudiantes (Main)

Este documento detalla el funcionamiento del módulo principal del sistema, el cual actúa como interfaz de usuario y controlador de las operaciones CRUD.

---

## 1. Importaciones y Configuración Inicial
En esta sección se preparan las dependencias y el espacio de memoria para los datos.

```python
# Importación del módulo json para posibles persistencias de datos a futuro
import json

# Importación de las funciones lógicas desde el archivo externo 'prueba.py'
from prueba import (
    registerStudent, 
    consultarStudent, 
    seachStudent, 
    updateStudent, 
    deleteStudent
)

# Inicialización de la lista global que servirá como base de datos en memoria
registers = []

```
## Definición de la Interfaz (Menú)
Este bloque gestiona la interacción visual. Puedes documentar el diseño de la interfaz de usuario.

```python

def Menu():
    """
    Función principal que mantiene el ciclo de vida de la aplicación.
    """
    while True:
        print("\n====================== BIENVENIDO ===============================")
        print("1. Register estudiante")
        print("2. Listener Student")
        print("3. Search Student")
        print("4. Update student")
        print("5. Delete Student")
        print("6. Exit programs")

        # Captura de la opción para dirigir el flujo del programa
        opcion = input("\nPor favor ingrese una opcion para continuar: ")

```
##  Lógica de Registro
Muestra cómo se validan los tipos de datos (int vs str) al registrar.

```python
         # Condicional del registro primera opcion  
        if opcion == "1":
            # Captura de atributos obligatorios del objeto Estudiante
            id_st = int(input("Por favor ingrese el ID: "))
            nombre = input("Por favor ingrese el Nombre: ")
            ageStudent = int(input("Por favor ingrese el Edad: "))
            programStudent = input("Por favor ingrese el programa: ")
            status = input("Por fovor ingrese el estado (Inactive/Active): ")
            
            # Envío de parámetros a la lógica de negocio en 'prueba.py'
            registerStudent(registers, id_st, nombre, ageStudent, programStudent, status)

```
##  Consulta y Búsqueda
Muestra la diferencia entre listar todo y realizar una búsqueda filtrada.

```python
        # Condicional # 2
        elif opcion == "2":
            # Muestra la totalidad de los datos en la lista actual
            consultarStudent(registers) 

        elif opcion == "3":
            # Proceso de búsqueda dinámica por atributo
            criterio = input("Buscar por (id/nombre): ")
            valor = input("Valor a buscar: ")
            if criterio == "id":
                valor = int(valor) # Conversión necesaria para búsqueda numérica
            seachStudent(registers, criterio, valor)

```
##  Actualización, Eliminación y Cierre
Documenta el uso de argumentos variables y la finalización del proceso.

```python
        # Validacion de la opcion #4
        elif opcion == "4":
            # Uso de kwargs (**{}) para actualizar campos específicos dinámicamente
            id_est = int(input("ID del estudiante a actualizar: "))
            campo = input("Campo a actualizar (nombre/edad/curso/status): ")
            valor = input("Nuevo valor: ")
            updateStudent(registers, id_est, **{campo: valor})

        elif opcion == "5":
            # Eliminación física del registro en la lista
            id_est = int(input("ID del estudiante a eliminar: "))
            deleteStudent(registers, id_est)

        elif opcion == "6":
            print("Saliendo del programa...")
            break # Termina el bucle while y cierra la aplicación

```
##  Ejecución del Programa
Documenta el punto de entrada principal.

```python
 # Si existe el archivo main se ejecutara el menu
if __name__ == "__main__":
    # Asegura que el menú solo corra si este script es el principal
    Menu()
