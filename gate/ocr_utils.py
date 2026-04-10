import easyocr
import cv2
import numpy as np
import re
import sys
import io

# Force UTF-8 for console output on Windows to prevent UnicodeEncodeError during model downloads
if sys.platform == 'win32':
    try:
        if isinstance(sys.stdout, io.TextIOWrapper) and sys.stdout.encoding != 'utf-8':
            sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
        if isinstance(sys.stderr, io.TextIOWrapper) and sys.stderr.encoding != 'utf-8':
            sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')
    except Exception:
        pass

_reader = None

def get_reader():
    global _reader
    if _reader is None:
        # EasyOCR prints progress bars with special characters that crash Windows consoles in cp1252
        # Initialize only when needed to keep startup fast
        _reader = easyocr.Reader(['en'], gpu=False)
    return _reader

def extract_roll_number(image_file):
    reader = get_reader()
    img_array = np.frombuffer(image_file.read(), np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)

    # Optimization: Resize large images to speed up OCR on CPU
    h, w = img.shape[:2]
    max_w = 800
    if w > max_w:
        ratio = max_w / float(w)
        img = cv2.resize(img, (max_w, int(h * ratio)), interpolation=cv2.INTER_AREA)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.resize(gray, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    gray = cv2.GaussianBlur(gray, (3, 3), 0)
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    results = reader.readtext(thresh)

    all_text = []
    for (bbox, text, confidence) in results:
        if confidence > 0.3:
            all_text.append(text.strip().upper())

    roll_pattern = re.compile(r'\b[A-Z]{2}\d{2}[A-Z]{2}\d{3}\b')
    for text in all_text:
        match = roll_pattern.search(text)
        if match:
            return match.group()

    for text in all_text:
        clean = re.sub(r'[^A-Z0-9]', '', text)
        if 8 <= len(clean) <= 12 and re.search(r'[A-Z]', clean) and re.search(r'\d', clean):
            return clean

    return None
