import os
# Importación de la librería estándar para manejar archivos con formato JSON
import json

# Función para registrar estudiantes con persistencia inicial en archivo
def registerStudent(registros, id, name, age, program, status):
    
    # Manejo de excepciones para cargar datos del JSON de forma segura
    try:
        # Intenta abrir el archivo en modo lectura
        with open("student.json", "r") as f:
            data = [] # Inicialización de variable de datos (pendiente de carga real)
    except FileNotFoundError:
        # Si el archivo no existe, crea una estructura base por defecto
        data = {"student":[]}
        with open("student.json", "w") as f:
            # Escribe la estructura inicial en el nuevo archivo físico
            json.dump(data, f)
    
    # Lógica de conversión: transforma el string del usuario en un valor booleano
    is_active = True if status.lower() == "activo" else False
    
    # Creación del diccionario (objeto) que representa al estudiante
    new_student = {
       "id": id,
       "nameStudent": name,
       "ageStudent": age,
       "programStudent": program,
       "statuStudent": is_active
    }
    
    # Agrega el nuevo diccionario a la lista 'registros' que reside en memoria RAM
    registros.append(new_student)
    print(f"Estudiante registrado: {name}")
    
    # Actualización del archivo físico JSON con los nuevos datos (formato legible)
    with open("student.json", "w") as f:
        json.dump(data, f, indent=4)

# Función para listar todos los estudiantes almacenados en la lista global
def consultarStudent(registros):
    # Validación: si la lista está vacía, informa al usuario y detiene la función
    if not registros:
        print("No hay estudiantes registrados.")
        return
    
    # Ciclo for para recorrer cada diccionario dentro de la lista
    for s in registros:
        # Impresión formateada accediendo a las llaves específicas del diccionario
        print(f"ID: {s['id']} | Nombre: {s['nameStudent']} | PROGRAMA: {s['programStudent']}   | Estado: {s['statuStudent']}")

# Función de búsqueda dinámica basada en un campo (llave) y un valor específico
def seachStudent(registros, criterio, valor):
    # Bandera (flag) para determinar si hubo coincidencias
    encontrado = False
    for s in registros:
        # Compara el valor de la llave elegida (criterio) con el valor buscado
        if s[criterio] == valor:
            print(f" Encontrado: {s}")
            encontrado = True
            
    # Si tras recorrer toda la lista la bandera sigue en False, informa el error
    if not encontrado:
        print(" No se encontró el estudiante.")

        # Función de actualización flexible mediante argumentos de palabra clave (**kwargs)
def updateStudent(registros, id_buscar, **kwargs):
    # Busca al estudiante por su identificador único (ID)
    for s in registros:
        if s['id'] == id_buscar:
            # Utiliza el método .update() para modificar solo los campos recibidos en kwargs
            s.update(kwargs)
            print(" Información actualizada !")
            return # Finaliza la función tras encontrar y actualizar el registro
            
    # Mensaje de error si el ID no coincide con ningún registro en la lista
    print(" Estudiante no encontrado!")
    
# Función para remover registros de la memoria
def deleteStudent(registros, id_buscar):
    # Uso de enumerate para obtener el índice (i) y el objeto (s) simultáneamente
    for i, s in enumerate(registros):
        # Validación de coincidencia por ID
        if s['id'] == id_buscar: 
            # Elimina el elemento de la lista usando su posición (índice)
            del registros[i]
            print(" Estudiante eliminado exitosamente !") 
            return
            
    # Si el ciclo termina sin encontrar el ID, se ejecuta esta alerta
    print(" El estudiante no existe") 


