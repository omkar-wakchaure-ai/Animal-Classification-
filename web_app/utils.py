import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image
import os

# Load the model you trained (verify the name matches your saved file)
MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'model', 'cattle_buffalo_model.h5')

# Global variable to hold the model
model = None

def load_animal_model():
    global model
    if model is None:
        model = tf.keras.models.load_model(MODEL_PATH)
    return model

def predict_animal(img_path):
    trained_model = load_animal_model()
    
    # Preprocessing to match training (224x224 and normalized)
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array /= 255.0

    prediction = trained_model.predict(img_array)
    
    # Logic: If > 0.5 it's Cattle (index 1), else Buffalo (index 0)
    if prediction[0][0] > 0.5:
        label = "Cattle"
        score = float(prediction[0][0]) * 100
    else:
        label = "Buffalo"
        score = (1 - float(prediction[0][0])) * 100
        
    return label, round(score, 2)