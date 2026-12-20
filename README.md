# 🏠 Indian House Price Prediction

## 📌 Project Description
Indian House Price Prediction is a Machine Learning-based web application that predicts house prices based on property details such as location, carpet area, number of bathrooms, balconies, floor number, and parking facilities.

The application uses Random Forest and Linear Regression algorithms to estimate house prices. It also stores prediction records in a MySQL database and provides an analytics dashboard.

## 🎯 Objectives
- Predict Indian house prices using Machine Learning.
- Compare Random Forest and Linear Regression models.
- Store prediction details in a MySQL database.
- Analyze prediction history through a Streamlit dashboard.
- Download prediction records as a CSV file.

## 🛠️ Technologies Used
- **Programming Language:** Python
- **Machine Learning:** Scikit-learn
- **Data Processing:** Pandas, NumPy
- **Web Framework:** Streamlit
- **Database:** MySQL
- **Model Storage:** Joblib
- **Development Tools:** VS Code, Google Colab
- **Version Control:** Git and GitHub

## ✨ Features
1. House price prediction using Machine Learning.
2. Random Forest and Linear Regression model selection.
3. User-friendly Streamlit interface.
4. MySQL database integration.
5. Automatic storage of prediction history.
6. Analytics dashboard with average, highest, and lowest predicted prices.
7. Location-wise prediction analysis.
8. Model usage comparison.
9. Prediction history display.
10. CSV download functionality.

## 📂 Project Structure

```text
Indian_House_Price_Prediction/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── .streamlit/
    └── secrets.toml
```

**Note:** The trained model file `dashboard_bundle.pkl` and private `secrets.toml` are kept locally and are not uploaded to GitHub.

## ⚙️ Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/rubasri1325/Indian-House-Price-Prediction.git
```

### 2. Open the Project Folder

```bash
cd Indian-House-Price-Prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 6. Configure the Required Files

Place your trained `dashboard_bundle.pkl` file in the project folder.

Configure your local MySQL database and Streamlit secrets before running the application.

### 7. Run the Application

```bash
python -m streamlit run app.py
```

## 🗄️ Database
The application uses MySQL to store house prediction records.

Database name: `house_price_db`

Table name: `prediction_history`

## 📊 Machine Learning Models
- Random Forest Regressor
- Linear Regression

The application allows users to select a model and obtain an estimated house price based on the entered property details.

## 📥 Prediction History
Users can view previous prediction records, analyze results, and download the history as a CSV file.

## 👩‍💻 Author
**Rubasri**

GitHub: [rubasri1325](https://github.com/rubasri1325)

## 📌 Note
The predicted prices are machine learning estimates and should not be treated as official property valuations.

## 📸 Project Screenshots

### Home Page
![Home Page](screenshots/home.png)

### Prediction Result
![Prediction Result](screenshots/prediction.png)

### Analytics Dashboard
![Analytics Dashboard](screenshots/analytics.png)

### Dataset Features
![Dataset Features](screenshots/features.png)