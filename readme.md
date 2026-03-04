ForenSight – AI Media Risk Analyzer 🔐

ForenSight is a browser-based forensic analysis tool designed to detect AI-generated and manipulated images using machine learning and digital forensic techniques.

The system analyzes uploaded images through a Chrome Extension interface, sends them to a FastAPI backend, and processes them using a CNN-based deep learning model combined with metadata analysis to determine the probability of synthetic or manipulated media.

This project demonstrates the integration of Machine Learning, Cybersecurity, and Browser Extension Development.

🚀 Features

AI-generated image detection using a Convolutional Neural Network (CNN)

Metadata forensic analysis (EXIF inspection)

Risk scoring engine for threat assessment

Chrome extension interface for easy interaction

FastAPI backend for real-time image analysis

PyTorch deep learning model integration

Modular architecture for future improvements

🛠️ Tech Stack
Frontend (Extension)

HTML

CSS

JavaScript

Chrome Extension API

Backend

Python

FastAPI

Uvicorn

Machine Learning

PyTorch

EfficientNet-B0

Torchvision

OpenCV

Pillow

📂 Project Structure
forensight/
│
├── extension/                 # Chrome Extension UI
│   ├── manifest.json
│   ├── popup.html
│   ├── popup.css
│   └── popup.js
│
├── backend/                   # Backend API
│   ├── main.py
│   ├── analyzer.py
│   ├── metadata.py
│   ├── risk_engine.py
│   ├── model_loader.py
│   ├── train_model.py
│   └── requirements.txt
│
├── dataset/                   # Training dataset
│   ├── train/
│   │   ├── real/
│   │   └── fake/
│   └── val/
│       ├── real/
│       └── fake/
│
├── model/                     # Trained model
│   └── forensight_model.pth
│
├── .gitignore
└── README.md
🧠 System Architecture
User Upload Image
        ↓
Chrome Extension Interface
        ↓
FastAPI Backend API
        ↓
Image Preprocessing
        ↓
CNN Model Analysis
        ↓
Metadata Forensics
        ↓
Risk Scoring Engine
        ↓
Result Display
⚙️ Installation Guide

Follow these steps after cloning the repository.

1️⃣ Clone the Repository
git clone https://github.com/yourusername/forensight-ai-media-risk-analyzer.git

Navigate to the project folder:

cd forensight-ai-media-risk-analyzer
2️⃣ Create Virtual Environment

Create a Python virtual environment:

python -m venv venv

Activate the environment.

Windows
venv\Scripts\activate
Mac/Linux
source venv/bin/activate
3️⃣ Install Dependencies

Go to backend directory:

cd backend

Install required packages:

pip install -r requirements.txt
4️⃣ Train the Machine Learning Model (Optional)

If you want to train the model from scratch:

python train_model.py

After training, the model will be saved in:

model/forensight_model.pth
5️⃣ Run the Backend API

Start the FastAPI server:

uvicorn main:app --reload

The server will run at:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs
🔌 Load Chrome Extension

To load the extension locally:

Open Chrome browser

Go to:

chrome://extensions

Enable Developer Mode

Click Load Unpacked

Select the folder:

forensight/extension

The extension will now appear in your browser.

🖼️ Using the Extension

Click the ForenSight extension icon

Upload an image

Click Scan Image

The extension sends the image to the backend

The system analyzes the image and displays the result

Example output:

AI Probability: 82%
Metadata Score: Suspicious
Risk Level: HIGH
Confidence: 91%
🧠 Machine Learning Pipeline

Image uploaded via Chrome Extension

Image sent to FastAPI backend

Image preprocessing (resize and tensor conversion)

CNN model extracts deep features

Softmax layer calculates probability

Metadata analysis checks EXIF integrity

Risk scoring engine generates final risk level

Result displayed in extension UI

🔐 Cybersecurity Importance

AI-generated media is increasingly used in:

Deepfake scams

Identity fraud

Social engineering attacks

Misinformation campaigns

ForenSight helps detect synthetic media using machine learning and digital forensic analysis, making it relevant for cybersecurity research and threat intelligence applications.

📊 Example Output
AI Probability: 78%
Metadata Integrity: Suspicious
Risk Level: HIGH
Confidence Score: 90%
🚀 Future Improvements

GAN fingerprint detection

Reverse image search integration

Adversarial attack detection

Forensic report dashboard

Cloud deployment

API authentication

Real-time browser image scanning

📜 License

MIT License

👨‍💻 Author

Developed by: Aaryan Vishwakarma

Cybersecurity Engineer | AI Security Enthusiast