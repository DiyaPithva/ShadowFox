import tensorflow as tf
import numpy as npcc
from tensorflow.keras.preprocessing import image

# Load trained model
model = tf.keras.models.load_model("model/image_tagging_model.h5")

# Image path (change this)
img_path = "test.png"

# Load and preprocess image
img = image.load_img(img_path, target_size=(224, 224))
img_array = image.img_to_array(img)
img_array = np.expand_dims(img_array, axis=0)
img_array /= 255.0

# Predict
prediction = model.predict(img_array)

if prediction[0][0] > 0.5:
    print("🐶 Dog")
else:
    print("🐱 Cat")
