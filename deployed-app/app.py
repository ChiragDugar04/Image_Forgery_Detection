import os
import numpy as np
import tensorflow as tf
from flask import Flask, render_template, request, jsonify

from PIL import Image, ImageChops, ImageEnhance
import io

app = Flask(__name__)

# The correct way to define the model path.
# It finds the directory of the current file, goes up one level,
# and then finds the model file. This is robust and portable.

MODEL_PATH = r'C:\Users\User\OneDrive\Desktop\image_forgery-detection\deployed-app\ela_cnn_model.h5'
TARGET_SIZE = (128, 128)

# --- ELA conversion function (replicated for self-containment) ---
def convert_to_ela_image(image_bytes, quality=90):
    """
    Converts an image from bytes to its ELA representation.
    """
    temp_filename = 'temp_file_name.jpg'
    try:
        image = Image.open(io.BytesIO(image_bytes)).convert('RGB')
        image.save(temp_filename, 'JPEG', quality=quality)
        temp_image = Image.open(temp_filename)
        ela_image = ImageChops.difference(image, temp_image)
        
        extrema = ela_image.getextrema()
        max_diff = max([ex[1] for ex in extrema])
        if max_diff == 0:
            max_diff = 1
        scale = 255.0 / max_diff
        
        ela_image = ImageEnhance.Brightness(ela_image).enhance(scale)
        return ela_image
    except Exception as e:
        print(f"Error processing image: {e}")
        return None
    finally:
        if os.path.exists(temp_filename):
            os.remove(temp_filename)

# --- Load the pre-trained model ---
try:
    model = tf.keras.models.load_model(MODEL_PATH)
    print("Model loaded successfully!")
except Exception as e:
    print(f"Error loading the model: {e}")
    model = None

# --- Routes ---
@app.route('/')
def index():
    """Renders the main page."""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Handles image upload and returns prediction."""
    if not model:
        return jsonify({'error': 'Model not loaded.'}), 500

    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    try:
        image_bytes = file.read()
        ela_image = convert_to_ela_image(image_bytes)
        if not ela_image:
            return jsonify({'error': 'Failed to process image.'}), 500
        
        img_array = np.array(ela_image.resize(TARGET_SIZE)) / 255.0
        img_array = np.expand_dims(img_array, axis=0)
        
        prediction = model.predict(img_array)
        is_forged = np.argmax(prediction, axis=1)[0]
        confidence = float(np.max(prediction))

        result = "Forged" if is_forged == 0 else "Authentic"
        
        return jsonify({
            'result': result,
            'confidence': f'{confidence:.2f}'
        }), 200
        
    except Exception as e:
        print(f"Prediction error: {e}")
        return jsonify({'error': 'An internal error occurred during prediction.'}), 500

if __name__ == '__main__':
    app.run(debug=True)
