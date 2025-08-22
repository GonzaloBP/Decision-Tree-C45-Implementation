import pandas as pd
import os
import random
from operaciones_dataset import extraer_todos_atributos_dataset

# carga_archivo.py

# Es un Modulo va agrupar un conjunto de funciones para ingresar un archivo de entrada *.csv que sera el dataset
# (su formato tendra un encabezado sera uno o mas atributos seguidos en la ultima columna por el atributo de clase) 
# Permitiendo hacer las verificacion minimas sobre el archivo ingresados para continuar con las operaciones posteriores.


def verificar_estructura (dataset,cantidad_columnas_minimas,cantidad_ejemplos_minimos): # verifica que el dataset.csv sea apto para el procesamiento
    """"Retorna un valor de verdad para saber si el dataset.csv es apto->tiene la cantidad de filas_columnas necesarias exigidas para su procesamiento"""
    dataset_apto = False
    cantidad_columnas_dataset = len(extraer_todos_atributos_dataset(dataset))
    cantidad_filas_dataset = len(dataset.index)
    # cantidad de columnas minimas del dataset a procesar >=3
    # cantidad de filas minimas del dataset a procesar >=10
    if ((cantidad_columnas_dataset >= cantidad_columnas_minimas) and (cantidad_filas_dataset >= cantidad_ejemplos_minimos)): 
        dataset_apto = True
    return dataset_apto

def esta_vacio_dataset (una_ruta_al_dataset_csv): # retorna un True si el archivo esta vacio
    """"retorna true si en la ruta se encuetra un archivo y su contenido esta vacio"""
    es_un_archivo = os.path.isfile(una_ruta_al_dataset_csv)
    es_un_archivo_vacio = (os.path.getsize(una_ruta_al_dataset_csv) == 0)
    return (es_un_archivo and es_un_archivo_vacio)

def obtener_dataset_original(una_ruta_al_dataset_csv): # obtiene el dataset de original
    """"Retorna un dataframe con el dataset_completo.csv de entrada"""
    dataset_original = pd.read_csv(una_ruta_al_dataset_csv,sep=";")
    return dataset_original   

def verificar_rango_particion (porcentaje_division): # verifico el porcentaje de entrenamiento si este pasa el otro tambien
    """Retorna true si el porcentaje de division ingresado para set de entrenamiento esta en un rango valido"""
    dividir_particion = False
    rango_entrenamiento_valido = range(50,95)
    if (porcentaje_division in rango_entrenamiento_valido):
            dividir_particion=True
    return dividir_particion


def obtener_dataset_entrenamiento(una_ruta_al_dataset_csv, porcentaje_entrenamiento,usar_semilla_aleatoria = False): # obtiene el dataset de entrenamiento 
    """Retorna el dataset de entrenamieto ingresando: un string con la ruta hacia el dataset.csv y el porcentaje de entrenamieto"""
    if usar_semilla_aleatoria == True:
        semilla = random.randint(1,100)
    else:
        semilla = 25
    dataset = pd.read_csv(una_ruta_al_dataset_csv,sep=";")
    dataset_entrenamiento = dataset.sample(frac=porcentaje_entrenamiento/100, random_state=semilla)
    return dataset_entrenamiento

def obtener_dataset_testeo(una_ruta_al_dataset_csv, porcentaje_testeo): # obtiene el dataset de testeo
    """Retorna el dataset de entrenamieto a partir de un string con la ruta hacia el dataset.csv y el porcentaje de testeo"""
    porcentaje_entrenamiento= (100 - porcentaje_testeo)
    dataset = pd.read_csv(una_ruta_al_dataset_csv,sep=";")
    dataset_entrenamiento = dataset.sample(frac=porcentaje_entrenamiento/100, random_state=25)
    dataset_testeo = dataset.drop(dataset_entrenamiento.index)
    return dataset_testeo

def obtener_dataset_testeo_resto_entrenamiento (una_ruta_al_dataset_csv,un_dataset_entrenamiento):
    """retorna el dataset de testeo dropeando los indexes del dataset entrenamieto del dataset original"""
    dataset = pd.read_csv(una_ruta_al_dataset_csv,sep=";")
    dataset_testeo = dataset.drop(un_dataset_entrenamiento.index)
    return dataset_testeo


def obtener_dataset_entrenamiento_testeo(una_ruta_al_dataset_csv, porcentaje_entrenamiento,usar_semilla_aleatoria = False): # obtiene el dataset de entrenamiento 
    """Retorna el dataset de entrenamieto ingresando: un string con la ruta hacia el dataset.csv y el porcentaje de entrenamieto"""
    if usar_semilla_aleatoria == True:
        semilla = random.randint(1,100)
    else:
        semilla = 25
    dataset = pd.read_csv(una_ruta_al_dataset_csv,sep=";")
    dataset_entrenamiento = dataset.sample(frac=porcentaje_entrenamiento/100, random_state=semilla)
    print(dataset_entrenamiento)
    dataset_testeo = dataset.drop(dataset_entrenamiento.index)
    print(dataset_testeo)
   