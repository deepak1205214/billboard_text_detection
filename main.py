import cv2
import numpy as np
import easyocr

# Initialize EasyOCR reader
reader = easyocr.Reader(['en'])

# Load image
input_path = 'images/billboard.jpg'
image = cv2.imread(input_path)
if image is None:
    raise FileNotFoundError(f"Cannot find image at {input_path}")

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply edge detection
edges = cv2.Canny(gray, 50, 150)

# Detect text using EasyOCR
results = reader.readtext(image)

# Copy image for output
output = image.copy()

print("🧾 Detected Text:")
for (bbox, text, conf) in results:
    # Draw bounding boxes around detected text
    (top_left, top_right, bottom_right, bottom_left) = bbox
    top_left = tuple(map(int, top_left))
    bottom_right = tuple(map(int, bottom_right))
    cv2.rectangle(output, top_left, bottom_right, (0, 255, 0), 2)
    cv2.putText(output, text, (top_left[0], top_left[1] - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    print(f"- {text} (Confidence: {conf:.2f})")

# Combine input and output images side-by-side
combined = np.hstack((image, output))

# Save and show
cv2.imwrite('images/output_billboard.jpg', output)
cv2.imshow("Billboard Text Detection (Input | Output)", combined)
cv2.waitKey(0)
cv2.destroyAllWindows()
