# Manual Técnico: Sistema de Clasificación de Documentos con Visión Computacional

Este manual describe detalladamente la arquitectura, el funcionamiento del código y los procedimientos técnicos del prototipo desarrollado para la Mesa de Partes de la UNSM-SM.

## 1. Arquitectura del Sistema

El sistema sigue un flujo lineal de procesamiento de imágenes denominado **Pipeline de Visión Computacional**.

```mermaid
graph TD
    A[Imagen de Entrada] --> B[Preprocesamiento]
    B --> C[Segmentación por Canal/Color]
    B --> D[Análisis de Regiones de Interés - ROI]
    C --> E[Detección de Sellos]
    D --> F[Detección de Firmas]
    E --> G[Fusión de Resultados]
    F --> G
    G --> H[Clasificación Final]
```

## 2. Descripción de Archivos

| Archivo | Función |
| :--- | :--- |
| `app.py` | Interfaz gráfica basada en Streamlit. Maneja la lógica de usuario y visualización. |
| `clasificador.py` | Motor principal. Contiene la lógica de procesamiento de imagen y detección de elementos. |
| `generar_datos.py` | Script de automatización para crear conjuntos de datos de prueba sintéticos. |
| `utils.py` | Herramientas de bajo nivel para dibujo, efectos de escaneado y manipulación de arreglos. |
| `requirements.txt` | Lista de dependencias necesarias para el funcionamiento. |

## 3. Funcionamiento del Pipeline (`clasificador.py`)

### 3.1. Preprocesamiento
Se utiliza la función `preprocess()` para:
- Convertir la imagen a **escala de grises**.
- Aplicar un **Umbral Adaptativo (Adaptive Thresholding)** con el algoritmo Gaussiano. Esto simula la binarización de Sauvola, permitiendo que el texto y los trazos resalten independientemente de la iluminación.

### 3.2. Detección de Sellos (`detect_stamp`)
Utiliza la detección por color en el espacio **HSV (Hue, Saturation, Value)**:
1. Se filtra el rango de color azul (100-140 en Hue).
2. Se genera una máscara binaria de los píxeles azules.
3. Se buscan contornos en la máscara.
4. Si un contorno supera un área mínima (100 píxeles), se valida como un **Sello Institucional**.

### 3.3. Detección de Firmas (`detect_signature`)
Se enfoca en una **Región de Interés (ROI)** predefinida (inferior derecha):
1. Se recorta el 30% inferior y 50% derecho del documento.
2. Se cuenta la densidad de píxeles activos (texto/trazos).
3. Si la densidad supera un umbral (500 píxeles), se asume la presencia de una **Firma**.

### 3.4. Simulación de MobileNetV2
Para el prototipo, la clasificación del **Tipo de Documento** (Solicitud, Oficio, Carta) se realiza mediante un mapeo de metadatos/keywords, simulando la salida que tendría una red neuronal convolucional entrenada en el layout del documento.

## 4. Generación de Datos Sintéticos

El archivo `utils.py` permite crear documentos realistas:
- **`draw_signature`**: Genera un trazo aleatorio mediante caminatas aleatorias de puntos.
- **`draw_stamp`**: Dibuja un círculo azul con texto "VALIDADO" y el logo de la universidad.
- **`add_scan_effect`**: Aplica rotaciones sutiles (`warpAffine`) y ruido gaussiano para simular el proceso de escaneado físico.

## 5. Guía de Instalación y Uso

### 5.1. Instalación Local
1. Clonar el repositorio.
2. Crear entorno virtual: `python -m venv venv`.
3. Instalar dependencias: `pip install -r requirements.txt`.

### 5.2. Ejecución
Para iniciar la interfaz web:
```bash
streamlit run app.py
```

## 6. Consideraciones Técnicas
- **Precisión Objetivo**: 96.4% (según informe).
- **Hardaware**: Optimizado para dispositivos de bajos recursos mediante el uso de OpenCV y modelos ligeros.
