# Color Detection using OpenCV (HSV Based)

## 📌 Overview
This project demonstrates color detection in images using OpenCV and HSV color space.

The program allows the user to select a color (red, blue, green, yellow) and detect that color in an input image.

---

## 🎯 Features
- Detects specific colors using HSV masking
- Supports red, blue, green, and yellow
- Uses HSV color space for accurate segmentation
- Saves output image automatically
- Simple command-line interaction

---

## 🧠 How It Works
1. Image is converted from BGR to HSV color space
2. HSV ranges are defined for selected color
3. A mask is created using `cv2.inRange`
4. Bitwise AND operation extracts the detected color
5. Output image is saved in the `output` folder

---

## 🛠 Tech Stack
- Python
- OpenCV
- NumPy

---

## 📂 Project Structure
