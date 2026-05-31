# Crea un sistema de ficheros con lectura/escritura, manejo de errores y expresiones regulares para validar datos.

import os

ruta_actual = os.getcwd()

print("---- Modificación de Ficheros ----")

def crear_archivo(nombre):
    nombre_archivo = f"{nombre}.txt"
    try:
        fichero = open(f"{nombre_archivo}", 'x')

    except:
        print("El archivo ya existe.")

def modificar_archivo(nombre, contenido):
    nombre_archivo = f"{nombre}.txt"
    ruta_archivo = f'{ruta_actual}/{nombre_archivo}'
    texto = f'{contenido}\n'

    try:
        if os.path.exists(ruta_archivo):
            fichero = open(f'{nombre_archivo}', 'a')
            fichero.write(texto)
            fichero.close()
        else:
            print("El archivo no existe.")
            eleccion = input("Desea crearlo?\n1.Si.\n2.No\n")
            match eleccion:
                case '1':
                    print("Creaciacion del archivo completado.")
                    fichero = open(f"{nombre_archivo}", 'x')
                    fichero = open(f'{nombre_archivo}', 'a')
                    fichero.write(texto)
                    fichero.close()
                case '2':
                    print("Ok, el archivo no se creo.")
                case _:
                    print("Eleccion no existe.")
       
    except:
        print("El archivo no existe")
        
def eliminar_archivo(nombre):
    archivo = f"{nombre}.txt"
    if os.path.exists(archivo):
        os.remove(archivo)
        print("Archivo eliminado correctamente.")
    else:
        print("El archivo no existe, no se puede eliminar lo que no existe.")

while True:
    print("="*50)
    user_eleccion = input("\nIngrese la herramienta a utilizar:\n1.Creación de archivos.\n2.Modificacion de archivos.\n3.Eliminar archivo.\n4.Salir\n")
    match user_eleccion:
        case '1':
            nombre_archivo = input("Ingrese el nombre del archivo a crear:\n")
            crear_archivo(nombre_archivo)

        case '2':
            nombre_archivo = input("Ingrese el nombre del archivo a modificar:\n")
            contenido = input("Ingrese el texto a añadir al archivo:\n")
            modificar_archivo(nombre_archivo, contenido)
        
        case '3':
            nombre_archivo = input("Ingrese el nombre del archivo a eliminar:\n")
            eliminar_archivo(nombre_archivo)

        case '4':
            print("Adiós")
            break
        case _:
            print("Eleccion no disponible")