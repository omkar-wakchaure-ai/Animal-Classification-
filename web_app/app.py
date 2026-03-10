from flask import Flask, render_template, request
import os
from utils import predict_animal

app = Flask(__name__)

# Determine the absolute path to the directory this script is in
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Configure upload folder relative to this script's location
# Path: web_app/static/uploads
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure the upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'file' not in request.files:
            return "No file part"
        file = request.files['file']
        if file.filename == '':
            return "No selected file"
        
        if file:
            # 1. Save the file to the physical path on your hard drive
            filename = file.filename
            save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(save_path)
            
            # 2. Predict using the absolute save_path
            label, score = predict_animal(save_path)
            
            # 3. Path for the HTML to display the image 
            # (Flask serves files from 'static', so we just need the relative sub-path)
            display_path = f"uploads/{filename}"
            
            return render_template('index.html', label=label, score=score, img_path=display_path)
            
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)