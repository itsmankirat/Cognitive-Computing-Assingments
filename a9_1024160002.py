import re

import cv2
import pytesseract
from fer import FER

# Install: pip install opencv-python pytesseract fer
# Also install Tesseract OCR and add it to PATH.

#1
medicine_image = cv2.imread("medicine_label.jpg")

if medicine_image is not None:
    gray_image = cv2.cvtColor(medicine_image, cv2.COLOR_BGR2GRAY)
    gray_image = cv2.threshold(gray_image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
    medicine_text = pytesseract.image_to_string(gray_image).strip()
    medicine_name = re.findall(r"[A-Za-z]+(?: [A-Za-z]+){0,2}", medicine_text)
    dates = re.findall(r"\b\d{2}[/-]\d{2}[/-]\d{2,4}\b", medicine_text)
    dosage = re.findall(r"\b\d+(?:\.\d+)?\s*(?:mg|ml|mcg|g)\b", medicine_text, re.IGNORECASE)

    print("Medicine Label:")
    print(medicine_text)
    if medicine_name:
        print("Possible medicine name:", medicine_name[0])
    print("Dates:", dates)
    print("Dosage:", dosage)
else:
    print("medicine_label.jpg not found")

#2
face_image = cv2.imread("face_expression.jpg")

if face_image is not None:
    detector = FER()
    result = detector.top_emotion(face_image)

    if result:
        emotion, score = result
        print("Emotion:", emotion)
        print("Confidence:", round(score * 100, 2), "%")
        if score < 0.50:
            print("The emotion result has low confidence and should be verified.")
    else:
        print("No face detected")
else:
    print("face_expression.jpg not found")
