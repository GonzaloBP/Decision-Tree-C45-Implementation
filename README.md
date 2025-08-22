# Implementación del Algoritmo C4.5 y Análisis Comparativo

> Proyecto final para la materia de Inteligencia Artificial (5º Nivel, Ingeniería en Sistemas de Información, UTN). Este repositorio contiene el código fuente de una aplicación de escritorio para generar árboles de decisión y el paper de investigación asociado.

## Resumen del Proyecto

Este proyecto tuvo un doble objetivo:
1.  **Desarrollar una aplicación funcional** en Python que implementa el algoritmo de árboles de decisión **C4.5** desde sus fundamentos teóricos.
2.  **Realizar un análisis comparativo** riguroso para evaluar el rendimiento (precisión y tiempo de ejecución) de dos criterios de división de nodos: **Ganancia de Información** y **Tasa de Ganancia**.

El resultado es una herramienta de software capaz de modelar datos y un trabajo de investigación que valida empíricamente las conclusiones teóricas del algoritmo.

## Características de la Aplicación

La aplicación desarrollada cuenta con una interfaz gráfica que permite al usuario:

-   **Importar Datasets:** Cargar archivos de datos en formato CSV para ser analizados.
-   **Configurar el Entrenamiento:** Definir el porcentaje del dataset que se utilizará para entrenar el modelo (split de datos).
-   **Seleccionar el Criterio de División:** Elegir entre "Ganancia de Información" o "Tasa de Ganancia" para la construcción del árbol.
-   **Generar y Visualizar el Modelo:** Crear el árbol de decisión y mostrar una representación gráfica del mismo utilizando Graphviz para una fácil interpretación.
-   **Validar el Modelo:** Aplicar el método de validación cruzada para obtener una medida robusta de la precisión del modelo.

## Stack Tecnológico y Metodologías

-   **Lenguaje:** Python
-   **Interfaz Gráfica (GUI):** PyQt5
-   **Manipulación de Datos:** Pandas
-   **Visualización de Áraboles:** Graphviz
-   **Empaquetado:** PyInstaller para crear el ejecutable.
-   **Conceptos de IA/ML:**
    -   Aprendizaje Supervisado
    -   Algoritmo C4.5 (implementado desde cero)
    -   Árboles de Decisión
    -   Validación Cruzada (Cross-Validation)

## Instalación y Uso

Existen dos formas de ejecutar la aplicación:

---

### 1. Instalación Rápida (Recomendada)

Este método utiliza el ejecutable pre-compilado.

1.  **Instalar Graphviz:** Descargue e instale el complemento desde la carpeta `Programa/Recursos`.
    -   **¡IMPORTANTE!** Durante la instalación, asegúrese de seleccionar la opción: `Add Graphviz to the system PATH for all users`.
2.  **Descomprimir:** Dentro de la carpeta `Programa`, descomprima el archivo `Ejecutable.7z`.
3.  **Ejecutar:** Ingrese a la carpeta `dist/mainWindow` y ejecute `mainWindow.exe`.

---

### 2. Instalación desde el Código Fuente

Este método es para desarrolladores que deseen ejecutar o modificar el código fuente.

1.  **Clonar el Repositorio:**
    ```bash
    git clone [URL-de-tu-repositorio]
    cd [nombre-del-repositorio]
    ```
2.  **Instalar Python:** Asegúrese de tener Python 3.8 o superior instalado y agregado al PATH.
3.  **Instalar Dependencias:** Abra una terminal en la carpeta `Programa` y ejecute:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Instalar Graphviz:** Siga el mismo paso 1 de la instalación rápida.
5.  **Ejecutar la Aplicación:**
    ```bash
    python Programa/mainWindow.py
    ```

## Paper de Investigación

El análisis teórico, la metodología de la simulación, los resultados obtenidos y las conclusiones del estudio comparativo están documentados en el siguiente paper:

📄 **[Análisis Comparativo de Medidas de Evaluación de Nodos en Árboles de Decisión.pdf](./[nombre-del-archivo-paper].pdf)**

*(Nota: Renombra el enlace para que coincida con el nombre de tu archivo PDF)*

## Autores

Este proyecto fue un esfuerzo colaborativo de:

-   **Gonzalo Benitez Peressi**
-   Martin Emanuel
-   Silvana Rodriguez
-   Maximiliano Sánchez

---
*Universidad Tecnológica Nacional - Facultad Regional Resistencia | Inteligencia Artificial | 2021*