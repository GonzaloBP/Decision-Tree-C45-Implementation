import pandas as pd
import math as m 
from operator import itemgetter

# operaciones_dataset.py 
# El modulo agrupa operaciones para obtener informacion de un dataset.csv ya ingresado y verificado. 
# Permitiendo conocer si una particion es pura, nombres de atributos, valor del atributo de clase segun mayor frecuencia en el dataset,
# obtener el nombre del atributo de clase, verificar casos base etc. Estaran presentes las operaciones comunes que seran utilizados por 
# el algoritmo de árbol de decisión, sumado a metodos especificos para implemetar los 2 criterios de division solicitados o sea por:
# -> ganancia de informacion y tasa de ganancia.
# Puede que existan algunas funciones no implementadas (por features que teniamos pensado hacer pero no fueron implementadas)


def listar_atributos_dataset(un_dataframe): # retorna una lista con  atributos del dataframe 
    """Retorna una lista de string donde cada elemento es el nombre de un atributo del dataset"""
    cantidad_columnas_dataset = ((list(un_dataframe.columns.values)))
    if (len(cantidad_columnas_dataset)>0):
        cantidad_columnas_dataset= cantidad_columnas_dataset[:-1] # elimino la variable de clase de la lista de atributos
    return cantidad_columnas_dataset 

def extraer_todos_atributos_dataset(un_dataframe): # retorna una lista con  atributos del dataframe 
    """Retorna una lista de string donde cada elemento es el nombre de un atributo del dataset"""
    cantidad_columnas_dataset = ((list(un_dataframe.columns.values)))
    return cantidad_columnas_dataset

def asignar_un_dataset_vacio(): 
    """retorna un dataset vacio"""
    return pd.DataFrame()

def es_atributo_puro(un_dataframe,un_atributo): # retorna un true, si todos los valores del atributo pasado en la entrada son iguales.
    """Retorna true si el string del atributo introducido como entrada es puro (todos sus valores son iguales)"""
    es_puro = len(un_dataframe[un_atributo].unique()) == 1
    return es_puro



def verificar_caso_base_vacio (un_dataframe): # Retorna true si el dataset esta vacio (solo tiene encabezados pero sin valores)
    """Retorna un true si el datasest de entrada esta vacio: dataframe-->Boolean"""
    return un_dataframe.empty


def obtener_nombre_atributo_clase(un_dataframe):  # retorna un string con el nombre del atributo de clase C 
    """"retorna un string con el nombre del atributo de clase C a partir de un dataframe de entrada"""
    dataset = un_dataframe
    #obtengo una lista con un solo elemento  con los nombres de los encabezados de cada columna
    # A partir de eso genero un string al extraer el ultimo elemento de la lista con pop()
    nombre_atributo_de_clase = (list(dataset.columns)).pop()
    return nombre_atributo_de_clase

def es_atributo_clase_puro(un_dataframe): # retorna un true, si todos los valores del atributo de clase son iguales.
    """Retorna true si el atributo de clase es puro (todos sus valores son iguales)"""
    el_atributo_clase = obtener_nombre_atributo_clase(un_dataframe)
    # retorna una lista de los valores unicos del atributo seleccionado en el dataframe.
    # si dicha lista solo tiene un valor entonces se comprueba que su longitud sea 1. Si lo es retorna true ergo es un atributo puro.
    es_puro = len(un_dataframe[el_atributo_clase].unique()) == 1
    return es_puro


def entropia_del_conjunto (dataset): 
    "retorna el valor de la entropia del dataset pasado en la entrada"
    entropia_conjunto  = []
    cantidad_total_ejemplos_en_D = dataset.shape[0] # |D|
    nombre_atributo_clase = obtener_nombre_atributo_clase(dataset) 
    valores_diferenes_Cj_del_atributo_clase =len(dataset[nombre_atributo_clase].unique())
    if (valores_diferenes_Cj_del_atributo_clase == 1):
        entropia_conjunto= [] #   la suma final me va a dar entropia cero 
    else:
        frecuencia=dataset[nombre_atributo_clase].value_counts()
        for index_Cj, cantidad in frecuencia.items():
        # aplico la formula de entropia del conjunto D   
            probabilidad = (-cantidad/cantidad_total_ejemplos_en_D)
            informacion = (m.log2(cantidad/cantidad_total_ejemplos_en_D))
            entropia_conjunto.append((probabilidad * informacion))
    return  round(((sum(entropia_conjunto))), 2) # redondeo  


def entropia_del_atributo(un_dataset,nombre_atributo):
    """Retorna el valor de entropia del atributo a partir del nombre del atributo y el dataset pasados en la entrada"""
    atributo_seleccionado = ''
    nombre_del_atributo_de_clase = obtener_nombre_atributo_clase(un_dataset)
    atributo_seleccionado = nombre_atributo
    valores_de_variable_clase = un_dataset[nombre_del_atributo_de_clase].unique()
    valores_del_atributo_seleccionado = un_dataset[atributo_seleccionado].unique()
    entropia_atributo_seleccionado = 0
    # para sacar la entropia del atributo necesito iterar sobre cada valor presente del atributo seleccionado para poder
    # ir haciendo la sumatoria de los diferentes terminos como indica la formula de entropia del atributo
    for valor_atributo in valores_del_atributo_seleccionado:
        entropia_de_un_valor = 0
        suma_Datributo = 0 # suma la cantidad del valor de un atributo con respecto a sus apariciones en los valores de la variable de clase.
        for valor_atributo_clase in valores_de_variable_clase:
            #obtengo la cantidad de apariciones del un valor de un atributo con respecto a un valor de la variable de clase
            cant_atributo_en_clase = len(un_dataset[atributo_seleccionado][un_dataset[atributo_seleccionado]==valor_atributo][un_dataset[nombre_del_atributo_de_clase]==valor_atributo_clase]) #|Dvalor_C-atributo|
            #Obtengo la cantidad de apariciones del atributo presentes en el dataset
            cant_atributo = len(un_dataset[atributo_seleccionado][un_dataset[atributo_seleccionado]==valor_atributo]) #|Datributo|dataset_nuevo
            probabilidad = cant_atributo_en_clase/cant_atributo  # creo que no deberia pasar pero: si el denominador da cero hay que hacer un try/except o algo evitar esto, faltan pruebas.
            try:
                informacion = m.log2(probabilidad) # si log2(0) me da error por lo que asigno cero por la excepcion
            except:
                informacion = 0
            # por ejemplo si estoy sacando la entropia de para el valor medio del atributo nivel de ingreso con el valor si la variable de clase,
            # con el for superior obtengo el resto de los terminos de la sumatoria o sea medio-no; bajo-si,bajo-no:
            entropia_de_un_valor = entropia_de_un_valor + ((-1)*probabilidad)*informacion
            suma_Datributo = suma_Datributo + cant_atributo_en_clase
        cantidad_ejemplos_dataset = len(un_dataset)
        termino_valor_de_entropia_atributo = suma_Datributo/cantidad_ejemplos_dataset # esto seria siguiendo el ejemplo: |Dvalor_C-atributo|/|Datributo|
        entropia_atributo_seleccionado = entropia_atributo_seleccionado + (termino_valor_de_entropia_atributo * entropia_de_un_valor)
    return round(((entropia_atributo_seleccionado)), 2) # redondeo 


def evaluar_impureza_del_conjunto_de_atributos(un_dataset):
    """Retorna una lista  con la menor entropia evaluada mas el nombre de dicho atributo a partir de un dataset de entrada"""
    lista_con_nombre_de_atributos = listar_atributos_dataset(un_dataset)
    evaluacion_de_impureza_de_atributos =[]
    atributo_con_menor_entropia = []
    for nombre_de_atributo in lista_con_nombre_de_atributos:
        entropia_de_un_atributo = entropia_del_atributo(un_dataset,nombre_de_atributo)
        evaluacion_de_impureza_de_atributos.append([entropia_de_un_atributo,nombre_de_atributo])
    atributo_con_menor_entropia = sorted(evaluacion_de_impureza_de_atributos, key=lambda evaluacion_de_impuereza_de_atributos: evaluacion_de_impuereza_de_atributos[0])
    # retorno el primer elemento de la lista que tiene la menor entropia.
    return atributo_con_menor_entropia[0]

def mejor_ganancia_de_informacion_particion_atributo (dataset):
    """Retorna una lista con la mayor ganancia de informacion de la particion mas el nombre del atributo que mas reduce la impureza"""
    entropia_del_conjunto_D = entropia_del_conjunto(dataset)
    atributo_con_menor_entropia = evaluar_impureza_del_conjunto_de_atributos(dataset)
    mayor_ganancia_de_informacion_particion = entropia_del_conjunto_D - atributo_con_menor_entropia[0]
    mayor_ganancia_de_informacion_particion = [(entropia_del_conjunto_D - atributo_con_menor_entropia[0]),atributo_con_menor_entropia[1]]
    return mayor_ganancia_de_informacion_particion

def obtener_subparticiones_de_atributo (dataset,atributo):
    """"Retorna una lista de pares:cada subbparticion mas el nombre del atributo de la rama, una por cada valor diferente del atributo ingresado segun el dataset de entrada"""
    subparticiones = []
    valores_unicos_atributo = dataset[atributo].unique()
    for valor_atributo in valores_unicos_atributo:
        subset_con_atributo = dataset[dataset[atributo] == valor_atributo]
        subset = subset_con_atributo.drop([atributo], axis=1)
        subparticiones.append([valor_atributo,subset])
    return subparticiones


# heuristica que se explica en el libro: Quinlan, JR: C4. 5 Programs for Machine Learning, Morgan Kaufmann, pag. 23
# para evaluar solo algunos atributos con la tasa de informacion, esto permite descartar aquellos casos donde teniamos el
# denominador (splitinfo)  con valores cero o muy proximos a este valor.
# basicamente se realiza un test: se calcula para cada atributos su ganancia de informacion, se obtiene el promedio de ganancia de informacion 
# del dataset. Solo aquellos atributos que tengan su tasa de informacion por encima del promedio van a ser evaluados con tasa de ganancia.


def obtener_todas_entropias_de_atributos(un_dataset):
    """Retorna una lista con pares: entropia del atributo mas el nombre de dicho atributo para todos los atributos(no el clase) presentes en el dataset de entrada"""
    lista_con_nombre_de_atributos = []
    lista_con_nombre_de_atributos = listar_atributos_dataset(un_dataset)
    evaluacion_de_impureza_de_atributos =[]
    atributo_con_entropia = []
    entropia_de_un_atributo = []
    for nombre_de_atributo in lista_con_nombre_de_atributos:
        entropia_de_un_atributo = entropia_del_atributo(un_dataset,nombre_de_atributo)
        evaluacion_de_impureza_de_atributos.append([entropia_de_un_atributo,nombre_de_atributo])
    return evaluacion_de_impureza_de_atributos

def obtener_todas_ganancias_de_atributos(un_dataset):
    """Retorna una lista con pares: ganancia de informacion del atributo mas el nombre de dicho atributo para todos los atributos(no el clase) presentes en el datset de entrada"""
    lista_ganancia_nombre_de_atributo = []
    entropia_del_conjunto_D = entropia_del_conjunto(un_dataset)
    lista_entropia_nombre_de_atributo = obtener_todas_entropias_de_atributos(un_dataset)
    for (entropia_atributo,nombre) in lista_entropia_nombre_de_atributo:
        ganancia_del_atributo = round((entropia_del_conjunto_D-entropia_atributo),2)
        lista_ganancia_nombre_de_atributo.append([ganancia_del_atributo,nombre])
    return lista_ganancia_nombre_de_atributo

def obtener_promedio_de_ganancia_de_atributos(un_dataset):
    """Retorna el promedio a partir de la ganancia de informacion  de los atributos (no el clase) presentes en el dataset"""
    lista_ganancia_nombre_atributos = obtener_todas_ganancias_de_atributos(un_dataset)
    sumatoria_de_ganancias = 0
    promedio_de_ganancia_de_atributos = 0
    cantidad_de_atributos = len(lista_ganancia_nombre_atributos)
    for (ganancia_atributo,nombre_atributo) in lista_ganancia_nombre_atributos:
        sumatoria_de_ganancias = sumatoria_de_ganancias + ganancia_atributo
    promedio_de_ganancia_de_atributos = round((sumatoria_de_ganancias/cantidad_de_atributos),2)
    return promedio_de_ganancia_de_atributos

def obtener_valor_de_clase_mas_frecuente (dataset):
    """Retorna el valor mas frecuente de la variable de clase del dataset pasado como entrada"""
    valor_de_clase_mas_frecuente = ""
    nombre_del_atributo_de_clase = obtener_nombre_atributo_clase(dataset)
    # defecto orden descendente por defecto por la primer fila tiene el valor de la variable de clase con la mayor frecuencia
    serie_por_frecuencia_valores_de_clase = dataset[nombre_del_atributo_de_clase].value_counts()
    # retorna el index(un string con el valor_atributo_clase) para la maxima frecuencia encontrada
    return serie_por_frecuencia_valores_de_clase.index[0]
    

def obtener_ganancias_de_informacion_aptas (dataset):
    """Retorna una lista de pares: ganancia de informacion(superior al promedio de ganancia) mas el nombre del atributo para todos los atributos (no de clase) presentes en el dataset"""
    promedio_de_ganancias_atributos = obtener_promedio_de_ganancia_de_atributos(dataset)
    lista_ganancia_nombre_atributos = obtener_todas_ganancias_de_atributos(dataset)
    ganancias_de_informacion_aptas = []
    for (ganancia_atributo,nombre_atributo) in lista_ganancia_nombre_atributos:
        if (ganancia_atributo > promedio_de_ganancias_atributos): 
            ganancias_de_informacion_aptas.append([ganancia_atributo,nombre_atributo])
    return ganancias_de_informacion_aptas

def obtener_atributos_con_ganancias_de_informacion_no_aptas (dataset): 
    """Retorna una lista con los nombres de los atributos cuya ganancia de informacion esta por debajo del promedio de todos los atributos del dataset de entrada"""
    promedio_de_ganancias_atributos = obtener_promedio_de_ganancia_de_atributos(dataset)
    lista_ganancia_nombre_atributos = obtener_todas_ganancias_de_atributos(dataset)
    atributos_no_aptos = []
    for (ganancia_atributo,nombre_atributo) in lista_ganancia_nombre_atributos:
        if (ganancia_atributo < promedio_de_ganancias_atributos): 
            atributos_no_aptos.append(nombre_atributo)
    return atributos_no_aptos

# tengo que tomar la lista de atributos no aptos y hacer una funcion que elimine todos las columnas con esos nombres de atributos.
# Esto me sirve luego para la parte de tasa de ganancia -> heristica planteada.

def eliminar_atributos_no_aptos_del_dataset (un_dataset, una_lista_atributos):
    """Retorna un dataset del cual sea han eliminado los atributos presentes en la lista de atributos pasados en la entrada """
    un_dataset.drop(una_lista_atributos, axis=1)
    return un_dataset

    
def obtener_splitinfo_de_atributo (un_dataset,un_atributo):
    """Retorna el valor de splitinfo del atributo a partir del nombre del atributo y el dataset pasados en la entrada"""
    atributo_seleccionado = un_atributo
    nombre_del_atributo_de_clase = obtener_nombre_atributo_clase(un_dataset)
    valores_de_variable_clase = un_dataset[nombre_del_atributo_de_clase].unique()
    valores_del_atributo_seleccionado = un_dataset[atributo_seleccionado].unique()
    cantidad_ejemplos_dataset = len(un_dataset)
    valor_split_info = 0
    for valor_atributo in valores_del_atributo_seleccionado:
        suma_Datributo = 0 # suma la cantidad del valor de un atributo con respecto a sus apariciones en los valores de la variable de clase.
        for valor_atributo_clase in valores_de_variable_clase:                                                                                                                                                      
            #obtengo la cantidad de apariciones del un valor de un atributo con respecto a un valor de la variable de clase
            cant_atributo_en_clase = len(un_dataset[atributo_seleccionado][un_dataset[atributo_seleccionado]==valor_atributo][un_dataset[nombre_del_atributo_de_clase]==valor_atributo_clase]) #|Dvalor_C-atributo|
            suma_Datributo = suma_Datributo + cant_atributo_en_clase
        probabilidad_subset = suma_Datributo/cantidad_ejemplos_dataset
        try:
            informacion_subset = m.log2(probabilidad_subset) # en caso de cero pongo una excepcion
        except:
            informacion_subset = 0
        valor_split_info = valor_split_info + (-1)*probabilidad_subset*informacion_subset
    return valor_split_info
        
def obtener_todas_tasas_de_ganancia_particion (un_dataset): #
    """Retorna una lista de pares: con la tasa de informacion mas el nombre para el dataset de entrada"""
    lista_tasa_de_ganancia = []
    ganancias_de_informacion_aptas = obtener_todas_ganancias_de_atributos (un_dataset)
    if (len(ganancias_de_informacion_aptas)>0):
        for (ganancia_atributo,nombre_atributo) in ganancias_de_informacion_aptas:
            split_info_atributo = obtener_splitinfo_de_atributo (un_dataset,nombre_atributo)
            if (split_info_atributo==0):
                tasa_informacion_atributo=0 # me permite convertir en hoja al usar el humbral luego. Ya no me aporta mas info.
            else:                        
                tasa_informacion_atributo = round((ganancia_atributo/split_info_atributo),2)
            lista_tasa_de_ganancia.append([tasa_informacion_atributo,nombre_atributo])
    return lista_tasa_de_ganancia

def promedio_tasas_ganancia_particion (un_dataset): 
    """Retorna el promedio de tasa de ganancia de la particion de entrada"""
    lista_de_tasas_ganancias = obtener_todas_tasas_de_ganancia_particion(un_dataset)
    total_tasas = 0
    for un_valor_tasa, un_atributo in lista_de_tasas_ganancias:
        total_tasas = total_tasas + un_valor_tasa
    promedio_tasa_ganancia = total_tasas/(len(lista_de_tasas_ganancias))
    return promedio_tasa_ganancia


def mejor_tasa_de_ganancia_particion (un_dataset):
    """Retorna una lista con un par de elementos, la tasa de ganancia mas alta mas el nombre del atributo"""
    conjunto_tasa_ganancia = obtener_todas_tasas_de_ganancia_particion(un_dataset)
    mejor_tasa_ganancia = sorted(conjunto_tasa_ganancia, key=itemgetter(0), reverse=True)
    return mejor_tasa_ganancia[0]

def obtener_valores_unicos(dataset,atributo):
    """"Retorna una lista con los valores unicos presentes en el atributo pasado como entrada"""
    valores_unicos_atributo = dataset[atributo].unique()
    return valores_unicos_atributo

def obtener_cantidad_del_valor_de_clase_mas_frecuente (dataset):
    """Retorna el valor mas frecuente de la variable de clase del dataset pasado como entrada"""
    valor_de_clase_mas_frecuente = ""
    nombre_del_atributo_de_clase = obtener_nombre_atributo_clase(dataset)
    # defecto orden descendente por defecto por la primer fila tiene el valor de la variable de clase con la mayor frecuencia
    serie_por_frecuencia_valores_de_clase = dataset[nombre_del_atributo_de_clase].value_counts()
    # retorna el index(un string con el valor_atributo_clase) para la maxima frecuencia encontrada
    return serie_por_frecuencia_valores_de_clase.iloc[0]

def obtener_confianza_nodo_hoja(dataset):
    """Retorna un string con confianza de un dataset puro o dadas las condiciones de un dataset mixto"""
    confianza = 0
    nombre_atributo_clase = obtener_nombre_atributo_clase(dataset)
    es_atributo_clase_puro = es_atributo_puro(dataset,nombre_atributo_clase)
    if (es_atributo_clase_puro): # atributo es puro
        confianza = 1
    else: # atributo con valores mixtos
        cantidad_ejemplos = len(dataset.index)
        mayor_frecuencia_valor = obtener_cantidad_del_valor_de_clase_mas_frecuente(dataset)
        confianza = str(mayor_frecuencia_valor)+'/'+str(cantidad_ejemplos)
    return confianza

def obtener_subparticion_especifica_atributo_valor(dataset,atributo,valor_atributo):
    "Retorna una subparticion sin el atributo y que cumple valores del valor_atributo especificado para un dataset de entrada"
    subparticiones = obtener_subparticiones_de_atributo (dataset,atributo)
    for un_valor_atributo,subparticion_del_valor in subparticiones:
        if (valor_atributo == un_valor_atributo):
            subpaticion_valor_atributo = subparticion_del_valor
    return subpaticion_valor_atributo
    