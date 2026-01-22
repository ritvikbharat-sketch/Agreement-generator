from flask import Flask, render_template, request, send_file, redirect
from docxtpl import DocxTemplate
from datetime import date
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = 'uploaded_templates'
ALLOWED_EXTENSIONS = {'docx'}
MAX_CONTENT_LENGTH = 5 * 1024 * 1024

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload-template', methods=['POST'])
def upload_template():
    template_type = request.form['template_type']
    file = request.files['template']
    if file and allowed_file(file.filename):
        filename = secure_filename(f"{template_type}_template.docx")
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
    return redirect('/')

@app.route('/driver')
def driver():
    return render_template('driver_form.html')

@app.route('/lease')
def lease():
    return render_template('lease_form.html')

@app.route('/generate-driver', methods=['POST'])
def generate_driver():
    doc = DocxTemplate(os.path.join(UPLOAD_FOLDER, 'driver_template.docx'))
    context = {
        'driver_name': request.form['driver_name'],
        'driver_phone': request.form['driver_phone'],
        'driver_address': request.form['driver_address'],
        'license_number': request.form['license_number'],
        'monthly_payout': request.form['monthly_payout'],
        'company_name': 'Your Company Name',
        'agreement_date': date.today().strftime('%d %B %Y')
    }
    output = 'Driver_Agreement.docx'
    doc.render(context)
    doc.save(output)
    return send_file(output, as_attachment=True)

@app.route('/generate-lease', methods=['POST'])
def generate_lease():
    doc = DocxTemplate(os.path.join(UPLOAD_FOLDER, 'lease_template.docx'))
    context = {
        'owner_name': request.form['owner_name'],
        'owner_address': request.form['owner_address'],
        'car_model': request.form['car_model'],
        'car_number': request.form['car_number'],
        'lease_amount': request.form['lease_amount'],
        'company_name': 'Your Company Name',
        'agreement_date': date.today().strftime('%d %B %Y')
    }
    output = 'Vehicle_Ownership_Agreement.docx'
    doc.render(context)
    doc.save(output)
    return send_file(output, as_attachment=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
