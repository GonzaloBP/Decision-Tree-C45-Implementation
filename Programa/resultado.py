from operaciones_dataset import *
from nodo_arbol import *
from carga import *



class Resultado (object):
    """Permite evaluar el modelo segun el dataset de testeo mostrando algunas medidas """
    
    def __init__ (self,un_modelo):
        self.mi_modelo = un_modelo
        self.mi_dataset_testeo = self.mi_modelo.dataset_testeo
        self.total_de_casos_de_prueba = len(self.mi_dataset_testeo)
        self.casos_bien_clasificados = len(self.mi_dataset_testeo) - self.obtener_cantidad_de_casos_mal_clasificados()
        self.precision = round(((self.casos_bien_clasificados/self.total_de_casos_de_prueba)*100),3)
        self.estado_consulta = None
        

    def comparar_prediccion_con_valor_real_de_clase (self,fila_dataset,nodo_actual): #un_nodo recibe al comienzo el nodo_padre del arbol
        """Retorna un True si encuetra una hoja (se explora el arbol) con el atributo de clase igual a el atributo/valor de una fila del dataset de testeo"""
        atributo_del_nodo_actual = nodo_actual.atributo
        valor_atributo_en_datasest = fila_dataset[atributo_del_nodo_actual]
        resultado = False
        for un_nodo in nodo_actual.conexiones:
            if (un_nodo.valor_rama == valor_atributo_en_datasest):
                resultado= True
        if resultado==False:
            return resultado    
        else:
            for nodo_conectado in nodo_actual.conexiones:
                if (nodo_conectado.valor_rama == valor_atributo_en_datasest):
                    if (nodo_conectado.soy_hoja == True):
                        valor_atributo_clase = fila_dataset.iloc[-1]
                        nodo_salida = nodo_conectado
                        return (nodo_salida.clase == valor_atributo_clase)
                    else:
                        self.comparar_prediccion_con_valor_real_de_clase(fila_dataset,nodo_conectado)


    def comparar_prediccion_con_valor (self,fila_dataset,nodo_actual): #un_nodo recibe al comienzo el nodo_padre del arbol
        """Retorna un True si encuetra una hoja (se explora el arbol) con el atributo de clase igual a el atributo/valor de una fila del dataset de testeo"""
        
        for un_nodo_hoja_nivel in nodo_actual.conexiones:
            formato_string_valor_rama_hoja = (str(un_nodo_hoja_nivel.valor_rama)).strip()
            formato_string_valor_atributo =(str(fila_dataset[nodo_actual.atributo])).strip()
            if ((formato_string_valor_rama_hoja == formato_string_valor_atributo) and un_nodo_hoja_nivel.soy_hoja==True):
                solucion = ( (str(un_nodo_hoja_nivel.clase)).strip() == (str(fila_dataset.iloc[-1])).strip())
                return  solucion
        else:
            valor_atributo_en_datasest = formato_string_valor_atributo
            resultado = False
            existe_camino_valido = []
        for un_nodo in nodo_actual.conexiones:
            a = (str(un_nodo.valor_rama)).strip()
            b = valor_atributo_en_datasest
            existe_camino_valido.append( a == b)
        resultado= any(existe_camino_valido)
        if resultado == False:
            return False
        else:
            #print(nodo_hoja.informacion)
            a = formato_string_valor_rama_hoja
            b = valor_atributo_en_datasest
        for a_node in nodo_actual.conexiones:
            if (((str(a_node.valor_rama)).strip()==valor_atributo_en_datasest) and a_node.soy_hoja != True):
                return self.comparar_prediccion_con_valor(fila_dataset,a_node)


    def obtener_prediccion_con_consulta (self,fila_dataset,nodo_actual): #un_nodo recibe al comienzo el nodo_padre del arbol
        """Retorna el valor de la clase si encuetra una hoja (se explora el arbol) con el atributo de clase igual a el atributo/valor de una fila del dataset de testeo"""
        for un_nodo_hoja_nivel in nodo_actual.conexiones:
            formato_string_valor_rama_hoja = ((str(un_nodo_hoja_nivel.valor_rama)).strip()).lower()
            formato_string_valor_atributo =((str(fila_dataset[nodo_actual.atributo])).strip()).lower()
            if ((formato_string_valor_rama_hoja == formato_string_valor_atributo) and un_nodo_hoja_nivel.soy_hoja==True):
                solucion = ( (str(un_nodo_hoja_nivel.clase)).strip()).lower()
                return  solucion
        else:
            valor_atributo_en_datasest = formato_string_valor_atributo
            resultado = False
            existe_camino_valido = []
        for un_nodo in nodo_actual.conexiones:
            a = ((str(un_nodo.valor_rama)).strip()).lower()
            b = valor_atributo_en_datasest
            existe_camino_valido.append( a == b)
        resultado= any(existe_camino_valido)
        if resultado == False:
            return False
        else:
            #print(nodo_hoja.informacion)
            a = formato_string_valor_rama_hoja
            b = valor_atributo_en_datasest
        for a_node in nodo_actual.conexiones:
            if ((((str(a_node.valor_rama)).strip()).lower()==valor_atributo_en_datasest) and a_node.soy_hoja != True):
                return self.obtener_prediccion_con_consulta(fila_dataset,a_node)
        

       

    def obtener_cantidad_de_casos_mal_clasificados(self):
        """Asigna la cantidad de casos mal clasificados por el modelo evalueando la prediccion vs el valor real de la clase"""
        dataset_testeo = self.mi_dataset_testeo
        cantidad_de_casos_mal_clasificados = 0
        for fila_nro in range(0,len(dataset_testeo)):
            nodo_actual = self.mi_modelo.mi_arbol.obtener_raiz_arbol()
            nodo_hoja_y_valor_real = self.comparar_prediccion_con_valor_real_de_clase(dataset_testeo.iloc[fila_nro],nodo_actual) # [nodo_hoja , valor_real_atributo_de_clase]
            if ( nodo_hoja_y_valor_real == False ):
                cantidad_de_casos_mal_clasificados = cantidad_de_casos_mal_clasificados + 1
        return cantidad_de_casos_mal_clasificados

    def validar_fila_dataframe_from_string (self,un_string):
        nombre_de_columnas = extraer_todos_atributos_dataset(self.mi_dataset_testeo)
        cantidad_de_columnas = len(nombre_de_columnas)
        ingreso_consulta_interface = un_string
        error_formato = False
        una_consulta = ingreso_consulta_interface.rsplit(";")
        if ((len(una_consulta) == 0) or (len(una_consulta)>cantidad_de_columnas)):
            error_formato = True
            self.estado_consulta =error_formato
        else:
            for valor in una_consulta:
                if len(valor)>50:
                    error_formato = True
                    self.estado_consulta =error_formato
        if error_formato==False:
            self.estado_consulta =False
 
    def obtener_prediccion (self, string_consulta):
        """Retorna el valor del valor de clase inferido por el modelo o false en caso de no poder clasificar"""
        nombre_de_columnas = extraer_todos_atributos_dataset(self.mi_dataset_testeo)
        fila_dataset = pd.DataFrame(columns=nombre_de_columnas)
        cantidad_eltos = len(string_consulta.rsplit(";"))
        una_consulta = string_consulta.rsplit(";")
        for elto in range(cantidad_eltos,len(nombre_de_columnas)):
            una_consulta.append("dummy-value-n*n")
        fila_dataset.loc[0]= una_consulta
        nodo_raiz = self.mi_modelo.mi_arbol.obtener_raiz_arbol()
        prediccion_valor_clase =self.obtener_prediccion_con_consulta(fila_dataset.loc[0],nodo_raiz)
        return prediccion_valor_clase