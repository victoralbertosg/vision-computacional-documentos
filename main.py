import os
import cv2
import glob
from generar_datos import generar_dataset
from clasificador import DocumentClassifier

def run_prototype():
    # 1. Generar datos de prueba
    print("\n--- PASO 1: Generando Datos de Prueba ---")
    dataset_dir = "dataset"
    output_dir = "output"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    generar_dataset(6, dataset_dir)

    # 2. Inicializar clasificador
    print("\n--- PASO 2: Inicializando Clasificador ---")
    classifier = DocumentClassifier()

    # 3. Procesar documentos
    print("\n--- PASO 3: Procesando y Clasificando ---")
    test_files = glob.glob(os.path.join(dataset_dir, "*.jpg"))
    
    validados = 0
    rechazados = 0

    for file_path in test_files:
        result = classifier.classify(file_path)
        
        # Guardar visualizacion
        viz = classifier.visualize_result(result)
        out_name = os.path.basename(file_path).replace(".jpg", "_result.jpg")
        cv2.imwrite(os.path.join(output_dir, out_name), viz)
        
        status = "OK" if result["valido"] else "FALTA ELEMENTO"
        print(f"[*] Archivo: {os.path.basename(file_path)} | Clasif: {result['tipo_predicho']} | Estatus: {status}")
        
        if result["valido"]: validados += 1
        else: rechazados += 1

    print("\n--- RESUMEN DE EJECUCION ---")
    print(f"Total procesados: {len(test_files)}")
    print(f"Documentos Validados (Firma + Sello): {validados}")
    print(f"Documentos Rechazados: {rechazados}")
    print(f"Resultados visuales guardados en: {output_dir}")

if __name__ == "__main__":
    run_prototype()
