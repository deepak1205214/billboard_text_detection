# 🪧 Billboard Text Detection – Text Recognition in Billboard Images

## 🧠 Overview
This project detects and extracts text content from billboard images using computer vision and OCR.  
It applies image preprocessing, edge enhancement, and optical character recognition (EasyOCR)  
to identify and highlight text regions automatically.

The algorithm performs:
- Grayscale conversion  
- Edge detection and enhancement  
- Text localization and recognition (EasyOCR)  
- Bounding box visualization  

---

## 🗂 Project Structure
billboard_text_detection/
│
├── main.py # Main program for text detection
├── README.md # Documentation file
│
├── images/ # Image folder
│ ├── billboard.jpg # Input billboard image
│ ├── output_billboard.jpg # Output image with detected text
│ 


---

## 🧰 Requirements
Install the required Python libraries:
```bash
pip install easyocr opencv-python numpy
