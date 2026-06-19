# 🏛️ Inscription: Ancient Inscription Classification & Analysis System

An intelligent, interactive web application built with **Flask** and **OpenCV** designed for the analysis, preprocessing, and classification of historical and ancient inscription images (such as *Ancient Brahmi*, *Tamil-Brahmi*, *Vatteluttu*, *Grantha*, and *Pallava*).

The system integrates a robust computer vision image processing pipeline with a MySQL relational database to manage training data, user registrations, administrative portals, and historical records.

---

## 🌟 Key Features

1. **Computer Vision & Image Processing Pipeline**:
   - **Resize**: Dimensions standardized to $224 \times 224$ pixels.
   - **Grayscale Conversion**: Reduces dimensional complexity for texture analysis.
   - **Gaussian Denoising**: Smooths out visual noise (5x5 kernel).
   - **Sobel Edge Detection**: Computes gradient magnitude of spatial intensity changes.
   - **Normalization**: Maps intensity values to $[0, 1]$ interval.
2. **Feature Metrics & Diagnostics**:
   - Extracts statistical values: *Mean*, *Standard Deviation*, *Edge Density*, *Sharpness* (Laplacian variance), *Brightness*, and *Contrast*.
   - Generates an 8-bin grayscale intensity distribution histogram.
   - Estimates a pseudo-confidence score derived from edge quality and image sharpness.
3. **Automated & Upload-based Classification**:
   - **Auto-Process (`/process/auto`)**: Batch scan and analyze preloaded dataset images in the classification folder.
   - **Upload (`/process/upload`)**: Dynamically upload files to extract feature metrics and classify inscriptions on the fly.
4. **Historical Database & Inscription Matching**:
   - Match query inscription images to historical translations stored in the MySQL database.
   - Cross-reference metadata using `static/test/year.csv` to fetch the chronological epoch (e.g., *7th Century*, *10th Century*).
5. **Authentication System**:
   - Separate login dashboards for **Users** and **Administrators**.
   - Admin view portal displaying all registered users.

---

## 📂 Project Directory Structure

```text
inscription/
├── database/
│   └── inscription.sql        # MySQL database schema & dump
├── static/
│   ├── classify/              # Dataset of sample inscription images (1-182)
│   ├── css/                   # Custom styles, Bootstrap, and libraries
│   ├── images/                # Background layouts, icons, and logo assets
│   ├── js/                    # Custom scripts, jQuery, and Bootstrap libraries
│   └── test/
│       ├── 33/                # Additional sample subfolders
│       └── year.csv           # Epoch/century mapping metadata
├── templates/                 # Jinja2 HTML layouts & UI pages
│   ├── index.html             # Homepage
│   ├── login.html             # User login portal
│   ├── register.html          # User registration portal
│   ├── admin.html             # Admin login & access panel
│   ├── process.html           # Inscription classification dashboard
│   ├── image_process.html     # Visualizer for image preprocessing steps
│   ├── test.html              # Image matching & historical translation portal
│   └── view.html              # Admin portal showing registered users list
├── main.py                    # Core Flask application, server routes, & image pipeline
├── requirements.txt           # Python dependency checklist
├── install.py                 # Convenience installation script
├── test1.py & test2.py       # Development testing / experimental scripts
└── README.md                  # System manual and documentation (This file)
```

---

## 🛠️ Prerequisites & System Requirements

Before setting up the project, ensure you have the following installed on your machine:
* **Python 3.8** or higher
* **MySQL Server** (usually run via [XAMPP](https://www.apachefriends.org/), [WampServer](https://www.wampserver.com/), or standalone MySQL community server)
* A modern web browser (Chrome, Edge, Firefox, Safari)

---

## 🚀 Setup & Installation Guide

Follow these steps to set up and run the project locally on your system:

### Step 1: Database Setup

**Option A: Automated Setup (Recommended)**
1. Ensure your local MySQL server (e.g., XAMPP, WampServer) is running.
2. Run the initialization script to automatically create the database and import the schema:
   ```bash
   python init_db.py
   ```

### Step 2: Dependencies Installation
Run the helper Python installation script to install all required dependencies:
```bash
python install.py
```

*Alternatively, install the requirements manually via `pip`:*
```bash
pip install -r requirements.txt
```

### Step 3: Start the Flask Application
Run the main server script:
```bash
python main.py
```
Upon successful execution, the Flask server starts in debug mode on port `5000`. You will see output similar to:
```text
 * Serving Flask app 'main'
 * Debug mode: on
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
```

---

## 📝 Usage Guide & Credentials

Open your browser and navigate to: **`http://localhost:5000`**

### Access Credentials
* **User Accounts**: Create a new account on the **Register** page, then log in.
* **Administrator Account**: 
  * **Username**: `admin`
  * **Password**: `admin`
  *(These credentials are preloaded in the `admin` database table).*

### Primary Portals
* **Home**: Introduction and menu navigation.
* **Admin Dashboard**: Log in to view registered user accounts (`/view`).
* **Registration / Login**: Set up user sessions to access processing features.
* **Process Inscriptions**:
  * Run **Auto-Process** to classify all pre-loaded photos inside `static/classify/` and return their calculated values in a neat, parsed view.
  * Upload a custom photo to classify it and see the metrics in real time.
* **Image Preprocessing**: Page illustrating how the pipeline alters raw images into edge maps.
* **Matching & Dating**: Upload an image filename (e.g. `33.jpg`, `36.jpg`, `37.jpg`, etc.) on the test portal to search the database and find its translation and century period from the records.
# inscription
