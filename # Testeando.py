# Testeando
# Final de AyED
import re
from typing import List
def importar_datos(archivo_nombre:str)->List:
    '''
    Importa datos provenientes de un archivo y los almacena en una lista de
    diccionarios. 
    Precondiciones: recibe un string representando el nombre del archivo
    Poscondiciones: devuelve la lista de diccionarios
    '''
    datos = []
    # patron_plataforma = re.compile(r"[WII],[DS],[PS2[3]]",re.IGNORECASE)
    try:
        # anio_valido = (str(year) for year in range(2006,2016))
        # if info["anio"] not in anio_valido:
            # continue
        with open(archivo_nombre,"rt",encoding = "utf-8") as archivo:
            linea = archivo.readline()
            while linea:
                linea.strip().split(",")
                info = {
                    "nombre":linea[1].strip().upper(),
                    "plataforma":linea[2].strip().upper(),
                    "anio":linea[3],
                    "genero":linea[4].strip().upper(),
                    "productor":linea[5].strip().upper(),
                    "ventas":linea[-1]


                }
                #anio_valido = (str(year) for year in range(2006,2016))
                #if info["anio"] not in anio_valido:
                    #continue
                datos.append(info)
                linea = archivo.readline()
    except FileNotFoundError as msg:
        print(f"Error: {msg}")
    else:
        print(f"Archivo cargado con exito, se cargaron {len(datos)}")
    return datos


def buscar(datos:List)->None:
    '''
    Busca juegos en funcion de la plataforma a partir de lo que ingresa
    el usuario.
    Precondiciones: recibe una lista de diccionarios
    Poscondiciones: No devuelve nada, solo escribe en la terminal
    '''
    sherlock = input("Ingrese el nombre de la plataforma a buscar: ").strip().upper()
    encontrado = False
    for d in datos:
        if sherlock in d["plataforma"]:
            print(d["nombre"],
                  d["plataforma"],
                  d["anio"],
                  d["genero"],
                  d["productor"],
                  d["ventas"])
            encontrado = True
    if not encontrado:
        print("No hay datos a mostrar")
    if len(datos) == 0:
        print("No hay datos cargados")
    
import json   
def exportar(datos:List)->None:
    '''Exporta los juegos a un archivo JSON.
    Precondiciones: recibe una lista de diccionarios.
    Poscondiciones: no devuelve nada, solo escribe en la pantalla'''
    plat = input("Ingrese la plataforma a exportar: ").upper()
    a_exportar = []
    for d in datos:
        if plat in d["plataforma"]:
            a_exportar.append(d)
    try:
        with open("juegos_por_plataforma.json","wt",encoding = "utf-8") as arch:
            json.dump(a_exportar,arch,indent = 4, ensure_ascii=False)
    except FileNotFoundError as msg:
        print(f"Error: {msg}")
    if len(datos) == 0:
        print("No hay datos cargados")
    else:
        print("Datos exportados a JSON")
    
def ventas(datos: List)->None:
    '''Muestra en pantalla las ventas de Pokemon.
    Precondiciones: recibe una lista de diccionarios
    Poscondiciones: no devuelve nada, escribe en la pantalla'''
    patron_pokemon = re.compile(r"p[oó]k[eé]m[oó]n",re.IGNORECASE)
    for d in datos:
        for game in d["nombre"]:
            if patron_pokemon.match(game):
                print(f"Juego: {game}, Ventas Globales: {d["ventas"]}")
    if len(datos) == 0:
        print("No hay datos cargados.")
    
def guardar(datos: List)->None:
    '''Guarda los datos en un archivo csv
    Precondiciones: recibe una lista de diccionarios
    Poscondiciones: no devuelve nada, guarda el archivo escrito en el directorio
    y escribe en la terminal'''
    try:
        with open("juegos_filtrados.csv","wt",encoding = "utf-8") as file:
            file.write("NOMBRE|PLATAFORMA|AÑO|GENERO|PRODUCTOR|VENTAS")
            for linea in datos:
                linea = f"{"nombre"},{"plataforma"},{"anio"},{"genero"},{"productor"},{"ventas"}"
                file.write(linea)
    except FileNotFoundError as msg:
        print(f"Error: {msg}")
    if len(datos) == 0:
        print("Aun no hay datos cargados")
    else:
        print("Archivo CSV guardado")



def main():
    datos = []
    while True:
        print("\n1. Importar datos")
        print("2. Buscar juegos por plataforma")
        print("3. Exportar juegos por plataforma filtrados")
        print("4. Ventas globales de Pokemon")
        print("5. Salir")
        opcion = input("Seleccione la opcion a realizar: ")
        if opcion == "1":
            datos = importar_datos("vgsales.csv")
            print("Datos importados")
        elif opcion == "2":
            if len(datos) == 0:
                print("No se cargaron datos")
            buscar(datos)
        elif opcion == "3":
            if len(datos) == 0:
                print("No se cargaron datos")
            exportar(datos)
        elif opcion == "4":
            if len(datos) == 0:
                print("No se cargaron datos")
            ventas(datos)
        elif opcion == "5":
            if len(datos) > 0:
                guardar(datos)
            else:
                print("No se cargaron datos")
            print("Fin de programa")
            break

main()





