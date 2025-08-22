from graphviz import Digraph
from operaciones_dataset import *
import pandas as pd

class Nodo(object):                                                     
    """Modela la informacion que cada nodo del arbol de decision debe contener para su utilizacion"""                                                  
    # constructor-inicializaciones de los valores de los atributos 
    def __init__(self, informacion=None, confianza=None,cantidad=None, ganancia=None, id_nodo=None, soy_hoja=None, conexiones=[],valor_rama=None):
        
        self.informacion = informacion #  es todo informacion a mostrar en la "etiqueta" del nodo 
        self.confianza = confianza # valor de la confianza 
        self.cantidad = cantidad   # cantidad de ejemplos en la particion n
        self.ganancia = ganancia # valor de ganancia o tasa de ganacia del nodo (depende de lo eligamos)
        self.id_nodo = id_nodo 
        self.soy_hoja = False
        self.conexiones = []  # conexiones con los nodos hijos de este nodo
        self.atributo = None # atributo del nodo (para un nodo de decision)
        self.clase = None # valor de la variable de clase (para un nodo hoja)
        self.valor_rama = None 



    def graficar_conexiones (self, f_graphviz_D):
        "Retorna un string formateado para ser renderizado, que contiene la informacion de los nodos hijos"
        if self.conexiones is not None:
            for un_nodo in self.conexiones:
                f_graphviz_D.edge(str(self.id_nodo), str(un_nodo.id_nodo), labeldistance='3',label=str(un_nodo.valor_rama))
        return   


    def cargar_informacion_nodo_hoja (self, dataset): # el dataset de entrada es puro o dadas las condiciones mixto (y se requiere una hoja)
        """"Retorna un nodo hoja parcialmente cargado con la informacion extraida del dataset de entrada"""
        self.confianza = obtener_confianza_nodo_hoja(dataset)
        self.cantidad = len(dataset.index)
        self.soy_hoja = True
        self.clase = obtener_valor_de_clase_mas_frecuente(dataset)
        self.informacion = "Valor:"+str(self.clase) + "\\n Confianza:"+ str(self.confianza)+"\\n cantidad: " +str(self.cantidad)
    
    def cargar_informacion_nodo_decision (self, dataset): 
        """Retorna un nodo de decision parcialmente cargado con la informacion extraida del dataset de entrada"""
        self.clase = obtener_valor_de_clase_mas_frecuente(dataset)
        self.cantidad = len(dataset.index)
        self.atributo = (mejor_ganancia_de_informacion_particion_atributo(dataset))[1] # atributo de la particion actual con la mejor ganancia
        self.ganancia = round((mejor_ganancia_de_informacion_particion_atributo(dataset))[0],2) # mayor valor de ganacia para el mejor atributo
        self.informacion = "Atributo:"+str(self.atributo) + "\\n Valor:"+str(self.clase)+"\\n ganancia: " +str(self.ganancia) +"\\n cantidad: " +str(self.cantidad)

    def cargar_informacion_nodo_decision_tasa (self, dataset,valor_tasa,nombre_atributo): 
        """Retorna un nodo de decision parcialmente cargado con la informacion extraida del dataset de entrada"""
        self.clase = obtener_valor_de_clase_mas_frecuente(dataset)
        self.cantidad = len(dataset.index)
        self.atributo = nombre_atributo # atributo de la particion actual con la mejor ganancia
        self.ganancia = valor_tasa # mayor valor de ganacia para el mejor atributo
        self.informacion = "Atributo:"+str(self.atributo) + "\\n Valor:"+str(self.clase)+"\\n tasa de ganancia: " +str(self.ganancia) +"\\n cantidad: " +str(self.cantidad)



class Arbol():
    """Permite guardar y buscar los nodos que se van a ir cargargando durante el algoritmo de arbol de decision"""

    def __init__(self): # constructor de la clase/inicializamos los atributos
        self.arbol = list()

    def obtener_raiz_arbol (self):
        """Retorna el nodo raiz del arbol"""
        return self.arbol[0]

    def generar_id_nodos (self):
        """Genera un id_nodo unico para cada nodo del arbol"""
        id_inicio = self.obtener_raiz_arbol().id_nodo # Con la funcion obtengo el objeto nodo raiz de ahi saco id_nodo raiz y a partir de este genero el conteo
        for un_nodo in self.arbol:
                un_nodo.id_nodo = id_inicio
                id_inicio = id_inicio + 1
            

    def agregar_nodo_arbol (self, un_nodo):
        """Agrega un nodo al arbol"""
        self.arbol.append(un_nodo)
        
    
    def obtener_cantidad_eltos_arbol(self):
        """Retorna la cantidad de elemetnos del arbol"""
        return len(self.arbol)
   

    def graficar_los_nodos(self,un_grafo,nodo_conectado):
        if (nodo_conectado.soy_hoja == True):
            un_grafo.node(str(nodo_conectado.id_nodo), str(nodo_conectado.informacion),color="red")
            un_grafo.render()
            return
        else:
            un_grafo.node(str(nodo_conectado.id_nodo), str(nodo_conectado.informacion),color="blue")
            un_grafo.render()
            for un_nodo in nodo_conectado.conexiones:
                un_grafo.edge(str(nodo_conectado.id_nodo), str(un_nodo.id_nodo), str(un_nodo.valor_rama))  
                un_grafo.render()                
                self.graficar_los_nodos(un_grafo,un_nodo)


    def render_arbol (self, nombre_grafico, filename, size):
        """Permite asignar cada id a los nodos del arbol y ser represetando por medio de un grafo dirigido"""
        grafo = Digraph(nombre_grafico,filename=filename,format="png") # aca a f le pasamos Digraph que es un grafo dirigido (inicializamos y le ponemos atributos a grafo)
        grafo.attr('node',style='rounded',shape='box')
        self.generar_id_nodos() # antes de graficar asignos todos los id a los nodos
        nodo_raiz = self.obtener_raiz_arbol()
        self.graficar_los_nodos(grafo,nodo_raiz)
        
            
           
            
            
         

        


