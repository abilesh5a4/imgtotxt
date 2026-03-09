from flask import Flask, render_template, request, url_for
import os
from werkzeug.utils import secure_filename
from PIL import Image
import pytesseract

# Windows path - already confirmed working on your system
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 8 * 1024 * 1024  # 8 MB limit

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET', 'POST'])
def index():
    extracted_text = ""
    image_url = None
    error = None

    if request.method == 'POST':
        if 'file' not in request.files:
            error = "No file part"
        else:
            file = request.files['file']
            if file.filename == '':
                error = "No selected file"
            elif file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)

                try:
                    img = Image.open(filepath)
                    extracted_text = pytesseract.image_to_string(img).strip()
                    if not extracted_text:
                        extracted_text = "(No readable text detected)"
                    image_url = url_for('static', filename=f'uploads/{filename}')
                except Exception as e:
                    error = f"Processing error: {str(e)}"
            else:
                error = "Allowed formats: png, jpg, jpeg, gif"

    return render_template('index.html',
                          extracted_text=extracted_text,
                          image_url=image_url,
                          error=error)

if __name__ == '__main__':
    app.run(debug=True)