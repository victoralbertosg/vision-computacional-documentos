import cv2
import numpy as np
import random

def create_document_base(width=800, height=1100):
    # Crear fondo blanco
    img = np.ones((height, width, 3), dtype=np.uint8) * 255
    return img

def draw_text(img, text, position, font_scale=0.8, color=(0, 0, 0), thickness=1):
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(img, text, position, font, font_scale, color, thickness, cv2.LINE_AA)

def draw_signature(img, position):
    x, y = position
    points = []
    curr_x, curr_y = x, y
    for _ in range(50):
        curr_x += random.randint(-5, 15)
        curr_y += random.randint(-5, 5)
        points.append((curr_x, curr_y))
    
    for i in range(len(points) - 1):
        cv2.line(img, points[i], points[i+1], (50, 20, 20), 2)

def draw_stamp(img, position):
    cv2.circle(img, position, 40, (150, 0, 0), 3)
    cv2.putText(img, "UNSM-SM", (position[0]-35, position[1]), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (150, 0, 0), 1)
    cv2.putText(img, "VALIDADO", (position[0]-35, position[1]+15), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (150, 0, 0), 1)

def add_scan_effect(img):
    # Añadir un poco de ruido y rotación ligera
    rows, cols, _ = img.shape
    angle = random.uniform(-0.5, 0.5)
    M = cv2.getRotationMatrix2D((cols/2, rows/2), angle, 1)
    img = cv2.warpAffine(img, M, (cols, rows), borderValue=(255, 255, 255))
    
    noise = np.random.normal(0, 2, img.shape).astype(np.uint8)
    img = cv2.add(img, noise)
    return img
