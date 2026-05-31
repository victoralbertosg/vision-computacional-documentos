import cv2
import os
import random
from utils import create_document_base, draw_text, draw_signature, draw_stamp, add_scan_effect

def generar_dataset(n=5, output_dir="dataset"):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    tipos = ["SOLICITUD", "OFICIO", "CARTA"]
    
    for i in range(n):
        tipo = random.choice(tipos)
        img = create_document_base()
        
        # Header
        draw_text(img, f"UNIVERSIDAD NACIONAL DE SAN MARTIN", (150, 50), font_scale=1.0, thickness=2)
        draw_text(img, f"MESA DE PARTES VIRTUAL", (250, 80), font_scale=0.7)
        
        # Document Body
        draw_text(img, f"DOCUMENTO: {tipo} N-00{i+1}", (50, 150), thickness=2)
        draw_text(img, "Por la presente, comunico que se ha procedido con el tramite", (50, 200))
        draw_text(img, "administrativo correspondiente al periodo 2026-I.", (50, 230))
        
        # Rand Elements
        has_signature = random.choice([True, False])
        has_stamp = random.choice([True, False])
        
        if has_signature:
            draw_signature(img, (500, 900))
        if has_stamp:
            draw_stamp(img, (150, 900))
            
        img = add_scan_effect(img)
        
        filename = f"{tipo.lower()}_{i}_{'ok' if has_signature and has_stamp else 'missing'}.jpg"
        cv2.imwrite(os.path.join(output_dir, filename), img)
        print(f"Generado: {filename}")

if __name__ == "__main__":
    generar_dataset(10)
