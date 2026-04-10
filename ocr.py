import pytesseract
from PIL import Image

def extract_text(image):
    try:
        pytesseract.image_to_string(image, config='--psm 6')
        return text
    except Exception as e:
        return str(e)


pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text(image):
    return pytesseract.image_to_string(image)