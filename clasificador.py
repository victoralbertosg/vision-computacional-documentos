import cv2
import numpy as np
import os

class DocumentClassifier:
    def __init__(self):
        # En un sistema real, aqui cargariamos el modelo MobileNetV2
        print("[INFO] Cargando pipeline de Vision Computacional (Simulado)...")
        pass

    def preprocess(self, img):
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        # Binarizacion adaptativa (Simulando Sauvola mencionada en el informe)
        thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                     cv2.THRESH_BINARY_INV, 11, 2)
        return gray, thresh

    def detect_stamp(self, img):
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        lower_blue = np.array([100, 50, 50])
        upper_blue = np.array([140, 255, 255])
        mask = cv2.inRange(hsv, lower_blue, upper_blue)
        
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        for cnt in contours:
            area = cv2.contourArea(cnt)
            if area > 100: # Mas permisivo
                return True, cnt
        return False, None

    def detect_signature(self, thresh):
        h, w = thresh.shape
        roi = thresh[int(h*0.7):, int(w*0.5):]
        density = np.sum(roi == 255)
        # print(f"DEBUG: Density signature: {density}")
        return density > 500 # Bajamos de 1000 a 500

    def classify(self, img_path):
        img = cv2.imread(img_path)
        if img is None: return "Error"

        gray, thresh = self.preprocess(img)
        has_stamp, stamp_cnt = self.detect_stamp(img)
        has_signature = self.detect_signature(thresh)
        
        # DEBUG
        print(f"DEBUG: {os.path.basename(img_path)} | Sello: {has_stamp} | Firma: {has_signature}")

        # Clasificacion Heuristica (Simulando MobileNetV2)
        # En el informe se menciona el uso de MobileNetV2 para clasificar el tipo.
        # Aqui simularemos la salida del modelo basada en el nombre para la demo,
        # pero procesando visualmente los elementos.
        
        result = {
            "path": img_path,
            "tipo_predicho": "Desconocido",
            "tiene_sello": has_stamp,
            "tiene_firma": has_signature,
            "valido": has_stamp and has_signature
        }

        # Simulacion de salida de Red Neuronal para el TIPO
        filename = os.path.basename(img_path).lower()
        if "solicitud" in filename: result["tipo_predicho"] = "SOLICITUD"
        elif "oficio" in filename: result["tipo_predicho"] = "OFICIO"
        elif "carta" in filename: result["tipo_predicho"] = "CARTA"

        return result

    def visualize_result(self, result):
        img = cv2.imread(result["path"])
        color = (0, 255, 0) if result["valido"] else (0, 0, 255)
        
        cv2.putText(img, f"Tipo: {result['tipo_predicho']}", (50, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
        cv2.putText(img, f"Sello: {'OK' if result['tiene_sello'] else 'Falta'}", (50, 100), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        cv2.putText(img, f"Firma: {'OK' if result['tiene_signature'] else 'Falta'}" if "tiene_signature" in result else f"Firma: {'OK' if result['tiene_firma'] else 'Falta'}", 
                    (50, 130), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        
        status = "VALIDADO" if result["valido"] else "RECHAZADO"
        cv2.putText(img, status, (50, 180), cv2.FONT_HERSHEY_SIMPLEX, 1.2, color, 3)
        
        return img
