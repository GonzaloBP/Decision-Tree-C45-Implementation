from os import closerange
import sys
from pandas.core.base import SelectionMixin
from main_ui import *
from PyQt5.QtWidgets import *
from PyQt5.QtCore import QObject, pyqtSlot
from modelo_ganancia_y_tasa import *
from resultado import *
import timeit
from carga import *


class MainWindow(QtWidgets.QMainWindow, Ui_MainWindow):

    QApplication.setStyle(QStyleFactory.create('Fusion'))

    file_name= "../../referencia"
    activar_ganview=[0]
    activar_tasaview=[0]
    consulta=" "
    resultado_ganancia=""
    resultado_tasa=" "

    def __init__(self):
        QtWidgets.QMainWindow.__init__(self)
        self.setupUi(self)
        self.btnImport.clicked.connect(self.open_file)
        self.btnGanancia.clicked.connect(self.generate_tree_ganancia)
        self.bntTasa.clicked.connect(self.generate_tree_tasa)
        self.btnPredecirGan.clicked.connect(self.capturar_valor_ganancia)
        self.btnPredecirTasa.clicked.connect(self.capturar_valor_tasa)
        self.btnGanView.clicked.connect(self.mostrar_modelo_ganancia)
        self.btnTasaView.clicked.connect(self.mostrar_modelo_tasa)
        self.btnGanView.setEnabled(False)
        self.btnTasaView.setEnabled(False)
        self.btnPredecirGan.setEnabled(False)
        self.btnPredecirTasa.setEnabled(False)


    def open_file(self):
        self.file_name = QFileDialog.getOpenFileName(self, "Abrir archivos", ".../.../Desktop")
        ruta= (os.path.split(self.file_name[0]))
        nombreDataset=ruta[1]
        self.lbDataset.setText(str(nombreDataset))
        self.btnGanView.setEnabled(False)
        self.btnTasaView.setEnabled(False)
        self.btnPredecirGan.setEnabled(False)
        self.btnPredecirTasa.setEnabled(False)
        self.bsTxt_Ganancia.clear()
        self.bsTxt_Tasa.clear()
        self.inPutGanancia.clear()
        self.inPutTasa.clear() 
    
    def capturar_valor_ganancia(self):
        self.consulta= self.inPutGanancia.text()
        result=self.resultado_ganancia
        result.validar_fila_dataframe_from_string(self.consulta)
      
        if result.estado_consulta:
            QMessageBox.information(self, 'Alerta - Formato erroneo','<center> Ingrese los valores de atributos separados por ";", no debe exceder la cantidad de columnas del dataset ingresado </center>', QMessageBox.Ok)
            return
        else:
            valor = result.obtener_prediccion(self.consulta)
            
            if valor != False:
                self.bsTxt_Ganancia.append( "Para la consulta: " + str(self.consulta) + "\n"
                                            +"El modelo predice que el valor de la clase correspondiente a su consulta es: " + str(valor) + "\n")
            else:
                self.bsTxt_Ganancia.append("Para la consulta: " + str(self.consulta) + "\n"
                                            + "El modulo no pudo predecir el valor del atributo clase, consulta con valores insuficientes o erroneos " + "\n")
                      
    def generate_tree_ganancia(self):
        porcentaje = self.sb_trainning.value()
        dataset_entrada = self.file_name[0]
        modelo = ModeloGananciaInfo(porcentaje, 0.05, False)
        
        try: 
            if len(dataset_entrada) == 0 :
                QMessageBox.information(self, 'Alerta','<center> Dataset no importado, importe un dataset para procesarlo </center>', QMessageBox.Ok)
                return
            elif esta_vacio_dataset(dataset_entrada) :
                QMessageBox.information(self, 'Alerta','<center> El dataset importado esta vacio, no es posible operar sobre el mismo. Importe un dataset nuevamente </center>', QMessageBox.Ok)
                return
            else:
                dataset_valido=obtener_dataset_original(self.file_name[0])
                if verificar_estructura(dataset_valido, 3, 10):
                    modelo.asignar_dataset_entrenamiento_testeo_desde_ruta_archivo(dataset_entrada)             
                else:
                    QMessageBox.information(self, 'Alerta', '<center>Estructura de dataset minima: 3 columnas (dos atributos y uno de clase )</center>'+ '\n'+ '<center>y 10 Instancias</center>', QMessageBox.Ok)
                    return
        except:
            QMessageBox.information(self, 'Alerta', '<center>Primero importe el Dataset para generar el modelo</center>', QMessageBox.Ok)
            return 
        
        tiempo_ejecucion_modelo= 0
        tiempo_inicio = timeit.default_timer()
        modelo.generar_modelo_predictivo()
        modelo.graficar_modelo_predictivo()
        self.bsTxt_Ganancia.clear()
        rt = Resultado(modelo)
        self.resultado_ganancia=rt
        tiempo_trascurrido = timeit.default_timer() - tiempo_inicio
        tiempo_ejecucion_modelo = tiempo_ejecucion_modelo + tiempo_trascurrido
        v = Validacion("ganancia de información",dataset_entrada,modelo.dataset_entrenamiento ,modelo.humbral,False)
        v.generar_dataset_entrenamiento_testeo_disjuntos()
        promedio_clasificador = v.obtener_resultados_modelo()
        self.btnGanView.setEnabled(True)
        self.btnPredecirGan.setEnabled(True)
              
        if promedio_clasificador >= 0:
            self.bsTxt_Ganancia.append("Resultados de " + (str(v.tipo_modelo)) + ":" + "\n"
                            + "Cantidad de total de casos de entrenamiento: " + str(len(rt.mi_modelo.dataset_entrenamiento)) + "\n"
                            + "Cantidad de total de casos de prueba: " + str(rt.total_de_casos_de_prueba) + "\n"
                            + "Porcentaje de entrenamiento utilizado:" + str(rt.mi_modelo.porcentaje_entrenamiento) +"%"+ "\n"
                            + "Porcentaje de testeo utilizado:" + str(100-rt.mi_modelo.porcentaje_entrenamiento) +"%" + "\n"
                            + "Precisión del modelo generado:" + str(rt.precision) +"%" + "\n"
                            + "Tiempo en generar el modelo:" + str(round(tiempo_ejecucion_modelo, 3)) + "seg" + "\n" + "\n"
                            + "Validación cruzada:"+ "\n" 
                            + "Promedio de precisiones con n=5: "+ str(v.obtener_resultados_modelo()) +"%" + "\n" + "\n")
        else:
            self.bsTxt_Ganancia.append("Genere el arbol y espere los resultados del modelo" + "\n")
            return  
       
        
    def mostrar_modelo_ganancia(self):
        dummy_modelo=ModeloGananciaInfo(50, 0.05, False)
        dummy_modelo.mostrar_imagen_en_visor_sistema()
    
    def capturar_valor_tasa(self):
        self.consulta= self.inPutTasa.text()
        result=self.resultado_tasa
        result.validar_fila_dataframe_from_string(self.consulta)
      
        if result.estado_consulta:
            QMessageBox.information(self, 'Alerta - Formato erroneo','<center> Ingrese los valores de atributos separados por ";", no debe exceder la cantidad de columnas del dataset ingresado </center>', QMessageBox.Ok)
            return
        else:
            valor = result.obtener_prediccion(self.consulta)
            
            if valor != False:
                self.bsTxt_Tasa.append( "Para la consulta: " + str(self.consulta) + "\n"
                                        +"El modelo predice que el valor de la clase correspondiente a su consulta es: " + str(valor) + "\n")
            else:
                self.bsTxt_Tasa.append("Para la consulta: " + str(self.consulta) + "\n"
                                        + "El modulo no pudo predecir el valor del atributo clase, consulta con valores insuficientes o erroneos " + "\n")
    
    
    def generate_tree_tasa(self):
        porcentaje = self.sb_trainning.value()
        dataset_entrada = self.file_name[0]
        modeloTasa = ModeloTasaGanancia(porcentaje, 0.05, False)

        try:
            if len(dataset_entrada) == 0 :
                QMessageBox.information(self, 'Alerta','<center> Dataset no importado, importe un dataset para procesarlo </center>', QMessageBox.Ok)
                return
            elif esta_vacio_dataset(dataset_entrada) :
                QMessageBox.information(self, 'Alerta','<center> El dataset importado esta vacio, no es posible operar sobre el mismo. Importe un dataset nuevamente </center>', QMessageBox.Ok)
                return
            else:
                dataset_valido=obtener_dataset_original(self.file_name[0])
                if verificar_estructura(dataset_valido, 3, 10):
                    modeloTasa.asignar_dataset_entrenamiento_testeo_desde_ruta_archivo(dataset_entrada)             
                else:
                    QMessageBox.information(self, 'Alerta', '<center>Estructura de dataset minima: 3 columnas (dos atributos y uno de clase )</center>'+ '\n'+ '<center>y 10 Instancias</center>', QMessageBox.Ok)
                    return
        except:
            QMessageBox.information(self, 'Alerta', '<center>Primero importe el Dataset para generar el modelo</center>', QMessageBox.Ok)
            return 
            
        tiempo_ejecucion_modelo= 0
        tiempo_inicio = timeit.default_timer()
        modeloTasa.generar_modelo_predictivo()
        modeloTasa.graficar_modelo_predictivo()
        self.bsTxt_Tasa.clear() 
        rt = Resultado(modeloTasa)
        self.resultado_tasa=rt
        tiempo_trascurrido = timeit.default_timer() - tiempo_inicio
        tiempo_ejecucion_modelo = tiempo_ejecucion_modelo + tiempo_trascurrido
        v = Validacion("tasa de ganancia",dataset_entrada,modeloTasa.dataset_entrenamiento ,modeloTasa.humbral,False)
        v.generar_dataset_entrenamiento_testeo_disjuntos()
        promedio_clasificador = v.obtener_resultados_modelo()
        self.btnTasaView.setEnabled(True)
        self.btnPredecirTasa.setEnabled(True)
        
        
        if promedio_clasificador >= 0:
            self.bsTxt_Tasa.append("Resultados de " + (str(v.tipo_modelo)) + ":" + "\n" 
                            + "Cantidad de total de casos de entrenamiento: " + str(len(rt.mi_modelo.dataset_entrenamiento)) + "\n"
                            + "Cantidad de total de casos de prueba: " + str(rt.total_de_casos_de_prueba) + "\n"
                            + "Porcentaje de entrenamiento utilizado:" + str(rt.mi_modelo.porcentaje_entrenamiento) +"%"+ "\n"
                            + "Porcentaje de testeo utilizado:" + str(100-rt.mi_modelo.porcentaje_entrenamiento) +"%" + "\n"
                            + "Precisión del modelo generado:" + str(rt.precision) +"%" + "\n"
                            + "Tiempo en generar el modelo:" + str(round(tiempo_ejecucion_modelo, 3)) + "seg" + "\n" + "\n"
                            + "Validación cruzada:"+ "\n" 
                            + "Promedio de precisiones con n=5: "+ str(v.obtener_resultados_modelo()) +"%" + "\n" + "\n")
        else:
            self.bsTxt_Tasa.append("Genere el arbol y espere los resultados del modelo" + "\n")

    def mostrar_modelo_tasa(self):
        dummy=ModeloTasaGanancia(50, 0.05, False)
        dummy.mostrar_imagen_en_visor_sistema()


if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    window = MainWindow()
    window.show()
    app.exec_()