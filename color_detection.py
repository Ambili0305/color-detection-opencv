import cv2
import numpy as np
import os

# Function to get HSV range
def get_hsv_range(color_name):
    if color_name == 'red':
        return [
            (np.array([0, 120, 70]), np.array([10, 255, 255])),
            (np.array([170, 120, 70]), np.array([180, 255, 255]))
        ]
    elif color_name == 'blue':
        return [(np.array([100, 150, 0]), np.array([140, 255, 255]))]
    elif color_name == 'green':
        return [(np.array([40, 40, 40]), np.array([80, 255, 255]))]
    elif color_name == 'yellow':
        return [(np.array([20, 100, 100]), np.array([40, 255, 255]))]
    else:
        print("Color not supported. Using red as default.")
        return get_hsv_range('red')

# User input
color_name = input("Enter color (red, blue, green, yellow): ").strip().lower()
image_path = input("Enter image filename (inside sample_images folder): ").strip()

image = cv2.imread(os.path.join("sample_images", image_path))

if image is None:
    print("Error: Image not found.")
    exit()

resized_image = cv2.resize(image, (500, 500))
hsv_image = cv2.cvtColor(resized_image, cv2.COLOR_BGR2HSV)

hsv_ranges = get_hsv_range(color_name)

mask = np.zeros(hsv_image.shape[:2], dtype=np.uint8)

for lower, upper in hsv_ranges:
    mask += cv2.inRange(hsv_image, lower, upper)

result = cv2.bitwise_and(resized_image, resized_image, mask=mask)

# Create output folder if not exists
os.makedirs("output", exist_ok=True)
output_path = os.path.join("output", "color_detection_output.jpg")
cv2.imwrite(output_path, result)

cv2.imshow("Original Image", resized_image)
cv2.imshow(f"{color_name.capitalize()} Detection", result)

cv2.waitKey(0)
cv2.destroyAllWindows()

print(f"Output saved to {output_path}")
