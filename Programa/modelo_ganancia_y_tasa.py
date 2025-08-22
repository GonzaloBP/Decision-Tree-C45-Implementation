from math import floor
from operator import truediv
from operaciones_dataset import *
from nodo_arbol import *
from carga import *
from resultado import *
import pandas as pd
import math as m  
import os,platform
 


class ModeloGananciaInfo(object):

    def __init__(self,un_porcentaje_entrenamiento,un_valor_humbral,semilla=False):
        self.dataset_entrenamiento = None
        self.dataset_testeo = None
        self.porcentaje_entrenamiento = un_porcentaje_entrenamiento
        self.mis_atributos_iniciales = None
        self.humbral = un_valor_humbral
        self.mi_arbol = Arbol()
        self.mi_arbol.agregar_nodo_arbol(Nodo(id_nodo=0))
        self.nodo_inicial_conectado = Nodo(id_nodo=1)
        self.semilla = semilla
        
    
    def arbol_decision (self,dataset_entrenamiento, atributos_del_dataset, arbol, nodo_conectado):
        """Genera un arbol construido por nodo hojas/decision que permite clasificar el valor del atributo de clase"""
        
        humbral=self.humbral
        if arbol.obtener_cantidad_eltos_arbol() == 1: # arbol vacio, usar nodo raiz
                un_nodo_actual = arbol.obtener_raiz_arbol()
        else: # usar el nodo_conectado para continuar expandiendo el arbol
                un_nodo_actual = nodo_conectado

        if es_atributo_clase_puro(dataset_entrenamiento):  
                un_nodo_actual.cargar_informacion_nodo_hoja(dataset_entrenamiento)
                arbol.agregar_nodo_arbol(un_nodo_actual) 
        elif len(atributos_del_dataset)== 0: # lista de atributos del dataset actual esta vacia
            un_nodo_actual.cargar_informacion_nodo_hoja(dataset_entrenamiento)
            arbol.agregar_nodo_arbol(un_nodo_actual) 
        else:
            lista_mejor_ganancia_atributo = mejor_ganancia_de_informacion_particion_atributo(dataset_entrenamiento) # [mejor_valor_ganacia,nombre_atributo]
            if (lista_mejor_ganancia_atributo[0] < humbral):
                un_nodo_actual.cargar_informacion_nodo_hoja(dataset_entrenamiento)
                arbol.agregar_nodo_arbol(un_nodo_actual)
            else:
                un_nodo_actual.cargar_informacion_nodo_decision(dataset_entrenamiento)
                arbol.agregar_nodo_arbol(un_nodo_actual)
                atributo_mas_puro = un_nodo_actual.atributo
                mis_valores_en_ramas = obtener_valores_unicos(dataset_entrenamiento,atributo_mas_puro)
                mis_subparticiones=[]
                for contador in range(0,len(mis_valores_en_ramas)):
                    un_valor_de_rama = mis_valores_en_ramas[contador]
                    subparticion = (obtener_subparticion_especifica_atributo_valor(dataset_entrenamiento,atributo_mas_puro,un_valor_de_rama))
                    mis_subparticiones.append([subparticion,un_valor_de_rama])
                for (una_subparticion,valor_rama) in mis_subparticiones:
                    if not una_subparticion.empty:
                        # obtengo toda la informacion restante para seguir con la recursion (Dj(ya tengo),Atributo,Nodo conectado)
                        next_subparticion = una_subparticion
                        next_atributos = listar_atributos_dataset(subparticion)
                        # el arbol es el mismo siempre, lo voy cargando durante la recursion con nodos.
                        next_nodo_actual = Nodo()
                        next_nodo_actual.valor_rama = valor_rama
                        un_nodo_actual.conexiones.append(next_nodo_actual)
                        arbol.agregar_nodo_arbol(next_nodo_actual)  
                        self.arbol_decision(next_subparticion, next_atributos, arbol, next_nodo_actual)          
        return arbol    
   
    def generar_modelo_predictivo(self):
        self.arbol_decision(self.dataset_entrenamiento, self.mis_atributos_iniciales, self.mi_arbol,self.nodo_inicial_conectado)
        return

    def graficar_modelo_predictivo(self):
        self.mi_arbol.render_arbol("grafo", filename='mi_arbol__Ganancia_Info', size='110')
        return

    def obtener_modelo_cargado(self):
        return self.mi_arbol

    def asignar_dataset_entrenamiento_testeo_desde_ruta_archivo(self,una_ruta_al_dataset_csv):
        es_dataset_apto = esta_vacio_dataset(una_ruta_al_dataset_csv)
        if esta_vacio_dataset(una_ruta_al_dataset_csv):
            return  not es_dataset_apto
        else:
            if self.semilla == True:
                valor_semilla = random.randint(1,100)
            else:
                valor_semilla = 25
            dataset = pd.read_csv(una_ruta_al_dataset_csv,sep=";")
            self.dataset_entrenamiento = dataset.sample(frac=self.porcentaje_entrenamiento/100, random_state=valor_semilla)
            self.dataset_testeo = dataset.drop(self.dataset_entrenamiento.index)
            self.mis_atributos_iniciales = listar_atributos_dataset(self.dataset_entrenamiento)
        return

    def asignar_dataset_entrenamiento_testeo_conteo_desde_ruta(self,una_ruta_al_dataset_csv,cantidad_ejemplos_de_entrenamiento):
        es_dataset_apto = esta_vacio_dataset(una_ruta_al_dataset_csv)
        if esta_vacio_dataset(una_ruta_al_dataset_csv):
            return  not es_dataset_apto
        else:
            if self.semilla == True:
                valor_semilla = random.randint(1,100)
            else:
                valor_semilla = 25
            dataset = pd.read_csv(una_ruta_al_dataset_csv,sep=";")
            self.dataset_entrenamiento = dataset.sample(n=cantidad_ejemplos_de_entrenamiento, random_state=valor_semilla)
            self.dataset_testeo = dataset.drop(self.dataset_entrenamiento.index)
            self.mis_atributos_iniciales = listar_atributos_dataset(self.dataset_entrenamiento)
        return    





    def asignacion_manual_dataset_entrenamiento (self,un_dataset_entrenamiento):
        self.dataset_entrenamiento = un_dataset_entrenamiento
        if self.mis_atributos_iniciales is None:
            self.mis_atributos_iniciales= listar_atributos_dataset(self.dataset_entrenamiento)
        return

    def asignacion_manual_dataset_testeo (self, un_dataset_testeo):
        self.dataset_testeo = un_dataset_testeo
        if self.mis_atributos_iniciales is None:
            self.mis_atributos_iniciales= listar_atributos_dataset(self.dataset_testeo)
        return
    
    def mostrar_imagen_en_visor_sistema(self):
        """muestra la imagen renderizada del arbol por el visor el sistema operativo"""
        sistema = platform.system()
        una_ruta_imagen ='..\..\dist\mainWindow\mi_arbol__Ganancia_Info.png'
        if sistema == "Windows":
            os.startfile(una_ruta_imagen)
        elif sistema == "Linux":
            os.system("eog ../../dist\mainWindow\mi_arbol_tasa_Ganancia.png")



class ModeloTasaGanancia(object):

    def __init__(self,un_porcentaje_entrenamiento,un_valor_humbral,semilla=False):
        self.dataset_entrenamiento = None
        self.dataset_testeo = None
        self.porcentaje_entrenamiento = un_porcentaje_entrenamiento
        self.mis_atributos_iniciales = None
        self.humbral = un_valor_humbral
        self.mi_arbol = Arbol()
        self.mi_arbol.agregar_nodo_arbol(Nodo(id_nodo=0))
        self.nodo_inicial_conectado = Nodo(id_nodo=1)
        self.semilla = semilla
        
    
    def arbol_decision (self,dataset_entrenamiento, atributos_del_dataset, arbol, nodo_conectado):
        """Genera un arbol construido por nodo hojas/decision que permite clasificar/predecir el valor del atributo de clase"""
        
        
        if arbol.obtener_cantidad_eltos_arbol() == 1: # arbol vacio, usar nodo raiz
                un_nodo_actual = arbol.obtener_raiz_arbol()
        else: # usar el nodo_conectado para continuar expandiendo el arbol
                un_nodo_actual = nodo_conectado
        humbral = self.humbral 

        #aplica o no la heristica -> implementar esta feature si queda tiempo
        #if (True):
        #    atributos_no_aptos = obtener_atributos_con_ganancias_de_informacion_no_aptas(dataset_entrenamiento) # atributos que no superan el promedio de ganancia
        #    dataset_apto = eliminar_atributos_no_aptos_del_dataset(dataset_entrenamiento,atributos_no_aptos) # solo analizo atributos con ganancia superior al promedio de ganancia
        #    atributos_del_dataset = listar_atributos_dataset (dataset_apto) # actualizo los atributos que quedaron luego del filtrado
        #else:
        dataset_apto = dataset_entrenamiento

        if es_atributo_clase_puro(dataset_apto): 
                un_nodo_actual.cargar_informacion_nodo_hoja(dataset_apto)
                arbol.agregar_nodo_arbol(un_nodo_actual) # fin linea 2
        elif len(atributos_del_dataset)== 0: # lista de atributos del dataset actual esta vacia
            un_nodo_actual.cargar_informacion_nodo_hoja(dataset_apto)
            arbol.agregar_nodo_arbol(un_nodo_actual) # fin linea 4
        else:
            #lista_mejor_tasa_ganancia_atributo = mejor_tasa_de_ganancia_particion(dataset_apto) # [mejor_valor_tasa_ganancia,nombre_atributo]
            mejor_tasa_ganancia = mejor_tasa_de_ganancia_particion(dataset_apto)
            if ((mejor_tasa_ganancia[0]) < humbral):
                un_nodo_actual.cargar_informacion_nodo_hoja(dataset_apto)
                arbol.agregar_nodo_arbol(un_nodo_actual)
            else:
                un_nodo_actual.cargar_informacion_nodo_decision_tasa(dataset_apto,mejor_tasa_ganancia[0],mejor_tasa_ganancia[1])
                arbol.agregar_nodo_arbol(un_nodo_actual)
                atributo_mas_puro = un_nodo_actual.atributo
                mis_valores_en_ramas = obtener_valores_unicos(dataset_apto,atributo_mas_puro)
                mis_subparticiones=[]
                for contador in range(0,len(mis_valores_en_ramas)):
                    un_valor_de_rama = mis_valores_en_ramas[contador]
                    subparticion = (obtener_subparticion_especifica_atributo_valor(dataset_apto,atributo_mas_puro,un_valor_de_rama))
                    mis_subparticiones.append([subparticion,un_valor_de_rama])
                for (una_subparticion,valor_rama) in mis_subparticiones:
                    if not una_subparticion.empty:
                        # obtengo toda la informacion restante para seguir con la recursion (Dj(ya tengo),Atributo,Nodo conectado)
                        next_subparticion = una_subparticion
                        next_atributos = listar_atributos_dataset(subparticion)
                        # el arbol es el mismo siempre 
                        next_nodo_actual = Nodo()
                        next_nodo_actual.valor_rama = valor_rama
                        un_nodo_actual.conexiones.append(next_nodo_actual)
                        arbol.agregar_nodo_arbol(next_nodo_actual)  
                        self.arbol_decision(next_subparticion, next_atributos, arbol, next_nodo_actual)          
        return arbol
        
        
    def generar_modelo_predictivo(self):
         self.arbol_decision(self.dataset_entrenamiento, self.mis_atributos_iniciales, self.mi_arbol,self.nodo_inicial_conectado)
         return
         
    
    def graficar_modelo_predictivo(self):
        self.mi_arbol.render_arbol("grafo", filename='mi_arbol_tasa_Ganancia', size='110')
        return

    def obtener_modelo_cargado(self):
        return self.mi_arbol

    def asignar_dataset_entrenamiento_testeo_desde_ruta_archivo(self,una_ruta_al_dataset_csv):
        es_dataset_apto = esta_vacio_dataset(una_ruta_al_dataset_csv)
        if esta_vacio_dataset(una_ruta_al_dataset_csv):
            return  not es_dataset_apto
        else:
            if self.semilla == True:
                valor_semilla = random.randint(1,100)
            else:
                valor_semilla = 25
            dataset = pd.read_csv(una_ruta_al_dataset_csv,sep=";")
            self.dataset_entrenamiento = dataset.sample(frac=self.porcentaje_entrenamiento/100, random_state=valor_semilla)
            self.dataset_testeo = dataset.drop(self.dataset_entrenamiento.index)
            self.mis_atributos_iniciales = listar_atributos_dataset(self.dataset_entrenamiento)
        return
    
    def asignar_dataset_entrenamiento_testeo_conteo_desde_ruta(self,una_ruta_al_dataset_csv,cantidad_ejemplos_de_entrenamiento):
        es_dataset_apto = esta_vacio_dataset(una_ruta_al_dataset_csv)
        if esta_vacio_dataset(una_ruta_al_dataset_csv):
            return  not es_dataset_apto
        else:
            if self.semilla == True:
                valor_semilla = random.randint(1,100)
            else:
                valor_semilla = 25
            dataset = pd.read_csv(una_ruta_al_dataset_csv,sep=";")
            self.dataset_entrenamiento = dataset.sample(n=cantidad_ejemplos_de_entrenamiento, random_state=valor_semilla)
            self.dataset_testeo = dataset.drop(self.dataset_entrenamiento.index)
            self.mis_atributos_iniciales = listar_atributos_dataset(self.dataset_entrenamiento)
        return 
    
    def asignacion_manual_dataset_entrenamiento (self,un_dataset_entrenamiento):
        self.dataset_entrenamiento = un_dataset_entrenamiento
        if self.mis_atributos_iniciales is None:
            self.mis_atributos_iniciales= listar_atributos_dataset(self.dataset_entrenamiento)
        return
    
    def asignacion_manual_dataset_testeo (self, un_dataset_testeo):
        self.dataset_testeo = un_dataset_testeo
        if self.mis_atributos_iniciales is None:
            self.mis_atributos_iniciales= listar_atributos_dataset(self.dataset_testeo)
        return

    def mostrar_imagen_en_visor_sistema(self):
        """muestra la imagen renderizada del arbol por el visor el sistema operativo"""
        sistema = platform.system()
        una_ruta_imagen ='..\..\dist\mainWindow\mi_arbol_tasa_Ganancia.png'
        if sistema == "Windows":
            os.startfile(una_ruta_imagen)
        elif sistema == "Linux":
            os.system("eog ../../dist\mainWindow\mi_arbol_tasa_Ganancia.png")



class Validacion (object):
    """Retorna informacion sobre la  precision del clasificador"""

    def __init__ (self,un_tipo_modelo,una_ruta_al_dataset_csv,un_porcentaje_entrenamiento,un_valor_humbral=0.05,semilla=False):
        self.tipo_modelo= un_tipo_modelo
        self.ruta_dataset_origen = una_ruta_al_dataset_csv
        self.porcentaje_entrenamiento = un_porcentaje_entrenamiento
        self.valor_humbral = un_valor_humbral
        self.minima_precision_clasificador = 0
        self.maxima_precision_clasificador = 0
        self.promedio_precision_clasificador = 0
        self.mis_dataset_entrenamiento_testeo_disyunto = None
        self.mi_semilla = semilla



    def obtener_resultados_modelo (self):
        """obtiene 5 resultados usando los dataset entrenamiento/testeo disyuntos"""
        mis_resultados_tasa = []
        total_precisiones = 0
        cantidad_de_dataset_disyuntos = len(self.mis_dataset_entrenamiento_testeo_disyunto)
        for dataset_entrenamiento_testeo in self.mis_dataset_entrenamiento_testeo_disyunto:
            if self.tipo_modelo == "tasa de ganancia":
                un_modelo = ModeloTasaGanancia(self.porcentaje_entrenamiento, self.valor_humbral,self.mi_semilla)
            else:
                un_modelo = ModeloGananciaInfo(self.porcentaje_entrenamiento, self.valor_humbral,self.mi_semilla)
            un_modelo.asignacion_manual_dataset_entrenamiento(dataset_entrenamiento_testeo[0])
            un_modelo.asignacion_manual_dataset_testeo(dataset_entrenamiento_testeo[1])
            un_modelo.generar_modelo_predictivo()  
            un_resultado_tasa = Resultado(un_modelo)
            mis_resultados_tasa.append(un_resultado_tasa.precision)
        self.maxima_precision_clasificador=  max(mis_resultados_tasa)
        self.minima_precision_clasificador = min(mis_resultados_tasa)  
        for una_precision_modelo in mis_resultados_tasa:
            total_precisiones = total_precisiones + una_precision_modelo
        self.promedio_precision_clasificador = round((total_precisiones/cantidad_de_dataset_disyuntos),2)
        return round((total_precisiones/cantidad_de_dataset_disyuntos),2)

    def generar_dataset_entrenamiento_testeo_disjuntos (self):
        """Genera una lista donde cada elto es una lista que contiene un dataset entrenamiento, dataset testeo (este ultimo es disyunto con otros dataset testeo)"""
        dataset_completo = obtener_dataset_original(self.ruta_dataset_origen)
        dataset_entrenamiento_testeo_disyuntos = []
        longitud_dataset_completo = len(dataset_completo.index)
        incremento = floor((longitud_dataset_completo/5)) # se van a crear 4 dataset de entrenamiento/testeo disyuntos
        index_actual = 0
        for contador in range(5):
            dataset_testeo = dataset_completo.iloc[index_actual:(index_actual+incremento)]
            index_actual = index_actual+incremento
            subset_entrenamiento = dataset_completo.drop(dataset_testeo.index)
            dataset_entrenamiento_testeo_disyuntos.append([subset_entrenamiento,dataset_testeo])
        self.mis_dataset_entrenamiento_testeo_disyunto = dataset_entrenamiento_testeo_disyuntos
        return

    def mostrar_precision_modelo(self):
        print("Modelo de:",self.tipo_modelo)
        print("Humbral usado:",self.valor_humbral)
        print("Promedio de precision del Modelo:",self.promedio_precision_clasificador)
        return