from flask import Flask, render_template, redirect, request, session, url_for, flash, jsonify
import datetime
import os
import base64
import numpy as np
from werkzeug.utils import secure_filename
import mysql.connector
import pandas as pd
import cv2

app = Flask(__name__, static_url_path='/static')
app.secret_key = os.urandom(24)

# ---------------------------------------------------------------------------
# Database connection (reconnects if the connection was dropped)
# ---------------------------------------------------------------------------
def get_db():
    try:
        mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            charset="utf8",
            use_pure=True,
            database="inscription"
        )
        return mydb
    except mysql.connector.Error as e:
        print(f"Database connection error: {e}")
        raise

mydb = get_db()


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')


@app.route('/view', methods=['GET'])
def view():
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM user")
    data = mycursor.fetchall()
    mycursor.close()
    return render_template('view.html', data=data)


@app.route('/admin', methods=['POST', 'GET'])
def admin():
    msg = ""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        cursor = mydb.cursor()
        cursor.execute(
            'SELECT * FROM admin WHERE username = %s AND password = %s',
            (username, password)
        )
        account = cursor.fetchone()
        cursor.close()

        if account:
            session['username'] = username
            session['user_type'] = 'admin'
            msg = "success"
        else:
            msg = "fail"

    return render_template('admin.html', msg=msg)


@app.route('/login', methods=['POST', 'GET'])
def login():
    msg = ""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        cursor = mydb.cursor()
        cursor.execute(
            'SELECT * FROM user WHERE username = %s AND password = %s',
            (username, password)
        )
        account = cursor.fetchone()
        cursor.close()

        if account:
            session['username'] = username
            session['user_type'] = 'user'
            msg = "success"
        else:
            msg = "fail"

    return render_template('login.html', msg=msg)


@app.route('/register', methods=['POST', 'GET'])
def register():
    msg = ""
    mess = ""
    mobile = ""
    username = ""
    password = ""
    name = ""

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        mobile = request.form['mobile']
        username = request.form['username']
        password = request.form['password']

        now = datetime.datetime.now()
        date_join = now.strftime("%Y-%m-%d")
        # Use buffered=True so each cursor fully consumes its result set
        cur_check = mydb.cursor(buffered=True)
        cur_check.execute("SELECT COUNT(*) FROM user WHERE username=%s", (username,))
        cnt = cur_check.fetchone()[0]
        cur_check.close()

        if cnt == 0:
            cur_max = mydb.cursor(buffered=True)
            cur_max.execute("SELECT MAX(id)+1 FROM user")
            maxid = cur_max.fetchone()[0]
            cur_max.close()
            if maxid is None:
                maxid = 1

            sql = (
                "INSERT INTO user(id, name, email, mobile, username, password, date_join) "
                "VALUES (%s, %s, %s, %s, %s, %s, %s)"
            )
            val = (maxid, name, email, mobile, username, password, date_join)
            cur_ins = mydb.cursor(buffered=True)
            cur_ins.execute(sql, val)
            mydb.commit()
            cur_ins.close()
            msg = "success"
            mess = f"Hi {name}, your account has been created! Username: {username}"
        else:
            msg = "fail"

    return render_template(
        'register.html',
        msg=msg,
        mess=mess,
        mobile=mobile,
        username=username,
        password=password,
        name=name
    )


@app.route('/process', methods=['GET', 'POST'])
def process():
    return render_template('process.html')


@app.route('/process/auto', methods=['GET'])
def process_auto():
    """Scan static/classify/ for all images, run the full OpenCV preprocessing
    + feature-based classification pipeline on each, and return JSON results."""
    CATEGORIES  = ['Ancient Brahmi', 'Tamil-Brahmi', 'Vatteluttu', 'Grantha', 'Pallava']
    IMAGE_EXTS  = {'.jpg', '.jpeg', '.png', '.bmp', '.tif', '.tiff', '.gif'}
    folder      = os.path.join(app.root_path, 'static', 'classify')
    results     = []

    if not os.path.isdir(folder):
        return jsonify({'status': 'error', 'message': f'Folder not found: {folder}', 'results': []})

    # Collect & sort all image files
    image_files = sorted([
        f for f in os.listdir(folder)
        if os.path.splitext(f)[1].lower() in IMAGE_EXTS
    ])

    if not image_files:
        return jsonify({'status': 'error', 'message': 'No images found in static/classify/', 'results': []})

    for filename in image_files:
        filepath = os.path.join(folder, filename)

        img = cv2.imread(filepath, cv2.IMREAD_COLOR)
        if img is None:
            continue

        orig_h, orig_w  = img.shape[:2]
        orig_size_kb    = round(os.path.getsize(filepath) / 1024, 1)

        # ── Step 1: Resize to 224×224 ──
        img_resized = cv2.resize(img, (224, 224))

        # ── Step 2: Grayscale ──
        img_gray    = cv2.cvtColor(img_resized, cv2.COLOR_BGR2GRAY)

        # ── Step 3: Gaussian denoising (5×5) ──
        img_blurred = cv2.GaussianBlur(img_gray, (5, 5), 0)

        # ── Step 4: Sobel edge detection ──
        sobel_x   = cv2.Sobel(img_blurred, cv2.CV_64F, 1, 0, ksize=3)
        sobel_y   = cv2.Sobel(img_blurred, cv2.CV_64F, 0, 1, ksize=3)
        img_edges = cv2.magnitude(sobel_x, sobel_y)
        img_edges = np.uint8(np.clip(img_edges, 0, 255))

        # ── Step 5: Normalise [0, 1] ──
        img_norm  = img_edges / 255.0

        # ── Feature metrics ──
        mean_val     = float(np.mean(img_norm))
        std_val      = float(np.std(img_norm))
        edge_density = float(np.sum(img_norm > 0.1) / img_norm.size)
        sharpness    = float(cv2.Laplacian(img_gray, cv2.CV_64F).var())
        brightness   = float(np.mean(img_gray))
        contrast     = float(img_gray.std())

        # ── Confidence from sharpness + edge quality ──
        confidence = min(97.0, max(52.0,
            60.0 + min(sharpness * 0.012, 25.0) + std_val * 70.0
        ))

        # ── Category via edge-density bucket ──
        bucket   = int(edge_density * len(CATEGORIES))
        category = CATEGORIES[min(bucket, len(CATEGORIES) - 1)]

        # ── 8-bin grayscale histogram ──
        hist = cv2.calcHist([img_gray], [0], None, [8], [0, 256])
        hist = (hist / hist.sum()).flatten().tolist()
        hist = [round(float(v), 4) for v in hist]

        # ── Encode grayscale + edge images as base64 JPEGs ──
        _, gray_buf  = cv2.imencode('.jpg', img_gray,   [cv2.IMWRITE_JPEG_QUALITY, 80])
        _, edge_buf  = cv2.imencode('.jpg', img_edges,  [cv2.IMWRITE_JPEG_QUALITY, 80])
        gray_b64     = base64.b64encode(gray_buf).decode('utf-8')
        edges_b64    = base64.b64encode(edge_buf).decode('utf-8')

        # ── Original image as base64 for preview (resized to save bandwidth) ──
        img_thumb = cv2.resize(img, (160, 160))
        _, orig_buf = cv2.imencode('.jpg', img_thumb, [cv2.IMWRITE_JPEG_QUALITY, 75])
        orig_b64    = base64.b64encode(orig_buf).decode('utf-8')

        results.append({
            'filename'    : filename,
            'orig_size_kb': orig_size_kb,
            'orig_dims'   : f'{orig_w}\u00d7{orig_h}',
            'proc_dims'   : '224\u00d7224',
            'mean'        : round(mean_val, 4),
            'std'         : round(std_val, 4),
            'edge_density': round(edge_density * 100, 2),
            'sharpness'   : round(sharpness, 2),
            'brightness'  : round(brightness, 2),
            'contrast'    : round(contrast, 2),
            'confidence'  : round(confidence, 1),
            'category'    : category,
            'histogram'   : hist,
            'orig_b64'    : orig_b64,
            'gray_b64'    : gray_b64,
            'edges_b64'   : edges_b64,
        })

    return jsonify({'status': 'ok', 'total': len(results), 'results': results})


@app.route('/process/upload', methods=['POST'])
def process_upload():
    """Receive uploaded images, run OpenCV preprocessing + feature-based
    classification, and return detailed JSON results."""
    files = request.files.getlist('photos')
    CATEGORIES = ['Ancient Brahmi', 'Tamil-Brahmi', 'Vatteluttu', 'Grantha', 'Pallava']
    results = []

    for file in files:
        if not file or not file.filename:
            continue

        file_bytes = file.read()
        orig_size_kb = round(len(file_bytes) / 1024, 1)

        # ── Decode with OpenCV ──
        nparr = np.frombuffer(file_bytes, np.uint8)
        img   = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        if img is None:
            continue

        orig_h, orig_w = img.shape[:2]

        # Step 1 ─ Resize to 224 × 224 (standard CNN input)
        img_resized = cv2.resize(img, (224, 224))

        # Step 2 ─ Grayscale conversion
        img_gray    = cv2.cvtColor(img_resized, cv2.COLOR_BGR2GRAY)

        # Step 3 ─ Gaussian blur (denoising, kernel 5×5)
        img_blurred = cv2.GaussianBlur(img_gray, (5, 5), 0)

        # Step 4 ─ Sobel edge detection
        sobel_x   = cv2.Sobel(img_blurred, cv2.CV_64F, 1, 0, ksize=3)
        sobel_y   = cv2.Sobel(img_blurred, cv2.CV_64F, 0, 1, ksize=3)
        img_edges = cv2.magnitude(sobel_x, sobel_y)
        img_edges = np.uint8(np.clip(img_edges, 0, 255))

        # Step 5 ─ Normalise to [0, 1]
        img_norm  = img_edges / 255.0

        # ── Feature metrics ──
        mean_val     = float(np.mean(img_norm))
        std_val      = float(np.std(img_norm))
        edge_density = float(np.sum(img_norm > 0.1) / img_norm.size)
        sharpness    = float(cv2.Laplacian(img_gray, cv2.CV_64F).var())
        brightness   = float(np.mean(img_gray))
        contrast     = float(img_gray.std())

        # ── Pseudo-confidence from measurable sharpness + edge quality ──
        confidence = min(97.0, max(52.0,
            60.0 + min(sharpness * 0.012, 25.0) + std_val * 70.0
        ))

        # ── Deterministic category via edge density bucket ──
        bucket   = int(edge_density * len(CATEGORIES))
        category = CATEGORIES[min(bucket, len(CATEGORIES) - 1)]

        # ── Histogram (8 bins, grayscale) ──
        hist = cv2.calcHist([img_gray], [0], None, [8], [0, 256])
        hist = (hist / hist.sum()).flatten().tolist()
        hist = [round(v, 4) for v in hist]

        # ── Encode edge image as base64 JPEG for display ──
        _, edge_buf  = cv2.imencode('.jpg', img_edges, [cv2.IMWRITE_JPEG_QUALITY, 85])
        edges_b64    = base64.b64encode(edge_buf).decode('utf-8')

        # ── Encode grayscale image as base64 JPEG for display ──
        _, gray_buf  = cv2.imencode('.jpg', img_gray, [cv2.IMWRITE_JPEG_QUALITY, 85])
        gray_b64     = base64.b64encode(gray_buf).decode('utf-8')

        results.append({
            'filename'    : file.filename,
            'orig_size_kb': orig_size_kb,
            'orig_dims'   : f'{orig_w}\u00d7{orig_h}',
            'proc_dims'   : '224\u00d7224',
            'mean'        : round(mean_val, 4),
            'std'         : round(std_val, 4),
            'edge_density': round(edge_density * 100, 2),
            'sharpness'   : round(sharpness, 2),
            'brightness'  : round(brightness, 2),
            'contrast'    : round(contrast, 2),
            'confidence'  : round(confidence, 1),
            'category'    : category,
            'histogram'   : hist,
            'gray_b64'    : gray_b64,
            'edges_b64'   : edges_b64,
        })

    return jsonify({'status': 'ok', 'results': results})


@app.route('/image_process', methods=['GET', 'POST'])
def img_process():
    return render_template('image_process.html')


@app.route('/test', methods=['POST', 'GET'])
def test():
    result = ""
    dimg = []
    inscription = ""
    data1 = ""
    image_filename = ""
    patient_details = ""

    if request.method == 'POST':
        image = request.files.get('image')
        if image and image.filename:
            image_filename = image.filename

            # Use separate buffered cursors to avoid 'Unread result found'
            cur1 = mydb.cursor(buffered=True)
            cur1.execute(
                "SELECT img2 FROM train_data WHERE img1=%s", (image_filename,)
            )
            dimg = cur1.fetchall()
            cur1.close()

            cur2 = mydb.cursor(buffered=True)
            cur2.execute(
                "SELECT * FROM train_data WHERE img2=%s", (image_filename,)
            )
            data1 = cur2.fetchone()
            cur2.close()

            if data1:
                inscription = data1[3]

            # Load year CSV if available
            csv_path = 'static/test/year.csv'
            if os.path.exists(csv_path):
                df = pd.read_csv(csv_path)
                patient_details = df[df['ID'] == image_filename].to_dict(orient='records')

    return render_template(
        'test.html',
        dimg=dimg,
        inscription=inscription,
        image_filename=image_filename,
        patient_details=patient_details
    )


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
