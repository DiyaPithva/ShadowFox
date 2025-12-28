# Image Tagging using TensorFlow

## 📌 Overview
This project implements an image tagging (image classification) system using a Convolutional Neural Network (CNN) built with TensorFlow and Keras. The model is trained to classify images into basic categories such as **Cat** and **Dog**.

## 🧠 Features
- CNN-based image classification
- Data augmentation for better generalization
- Handles corrupted images
- Easy to extend for more classes (e.g., car)

## 📂 Project Structure
- `train.py` – Train the CNN model
- `app.py` – Test the model on new images
- `clean_dataset.py` – Removes corrupted images
- `test.png` – Sample image for testing
- `.gitignore` – Excludes dataset and large files

## ▶️ How to Run
### 1️⃣ Install dependencies
```bash
pip install tensorflow pillow numpy

2. Train the model:
    python train.py
   
3. Test with an image:
   python app.py

