# 🏡 EstateIQ – House Price Prediction

An AI-powered House Price Prediction Web Application built using Python, Machine Learning, Flask, HTML and CSS.

EstateIQ predicts estimated house prices based on property area, number of bedrooms, bathrooms and location in Pune.

## 🚀 Project Overview

EstateIQ is a Machine Learning project that uses **Linear Regression** to estimate house prices.

Users can enter property details and instantly receive an estimated property value. The application also maintains recent prediction history and displays a price comparison graph.

## 📸 Screenshots

### Homepage
![EstateIQ Homepage](screenshots/homepage.png)

### Prediction Result
![Prediction Result](screenshots/prediction.png)

### Prediction History and Graph
![Prediction History](screenshots/history.png)

## ✨ Features

- House price prediction using Machine Learning.
- Property details input form.
- Supports five Pune locations.
- Input validation for property details.
- Recent prediction history.
- Clear prediction history option.
- Interactive price comparison graph.
- Responsive web interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Pandas | Data processing |
| Scikit-learn | Machine Learning |
| Linear Regression | Price prediction |
| Flask | Web application framework |
| HTML | Website structure |
| CSS | Website styling |
| JavaScript | Frontend functionality |
| Chart.js | Price comparison graph |

## 📊 Machine Learning Model

**Algorithm:** Linear Regression

**Input Features:**
- Area (sq. ft.)
- Bedrooms
- Bathrooms
- Location

**Target Variable:** House Price (Lakhs)

Location is converted into numerical columns using One-Hot Encoding before model training.

### Model Evaluation

| Metric | Result |
|---|---:|
| MAE | 3.33 |
| MSE | 24.56 |
| R² Score | 0.9518 |

These results are based on a small, synthetic educational dataset and should not be interpreted as evidence of real-world property valuation accuracy.

## 📍 Supported Locations

- Baner
- Wakad
- Hinjewadi
- Kothrud
- Hadapsar

## 📁 Project Structure

```text
EstateIQ-House-Price-Prediction/
│
├── dataset/
│   └── house_data.csv
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── app.py
├── house_prediction.py
├── model.pkl
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SanskrutiSup/EstateIQ-House-Price-Prediction.git
```

### 2. Open the project folder

```bash
cd EstateIQ-House-Price-Prediction
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment (Windows)

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Flask application

```bash
python app.py
```

### 7. Open in your browser

```text
http://127.0.0.1:5000
```

## 🧪 Sample Prediction

Example property details:

- Area: 1600 sq. ft.
- Bedrooms: 3
- Bathrooms: 2
- Location: Baner

The application generates an estimated property price using the trained model.

## ⚠️ Disclaimer

This project uses a small, synthetic dataset created for educational and demonstration purposes. The predicted prices are not actual market valuations and should not be used for real estate investment or purchasing decisions.

## 👩‍💻 Author

**Sanskruti Supekar**

Computer Science Student

[GitHub Profile](https://github.com/SanskrutiSup)

---

⭐ If you find this project interesting, feel free to explore the repository!