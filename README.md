# 🎓 Student Dropout Risk Prediction System

## 📌 Project Overview

The **Student Dropout Risk Prediction System** is a Machine Learning-based application designed to predict whether a student is likely to drop out or continue their studies.

The system analyzes academic performance, demographic information, financial background, attendance, student engagement, and well-being factors to generate predictions.

It integrates a Scikit-learn ML pipeline with FastAPI and Streamlit to provide an interactive prediction experience.

## 🎯 Key Features

- Predicts student dropout risk using Machine Learning.
- Handles missing values through automated preprocessing.
- Performs numerical scaling and categorical encoding.
- Uses Logistic Regression for classification.
- Provides REST API integration using FastAPI.
- Offers an interactive interface using Streamlit.
- Supports real-time student risk predictions.

## 🛠️ Technical Skills & Technologies

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn, Logistic Regression |
| Data Preprocessing | SimpleImputer, OneHotEncoder, StandardScaler |
| ML Workflow | Pipeline, ColumnTransformer |
| Backend | FastAPI |
| Frontend | Streamlit |
| Model Serialization | Joblib |
| API Communication | REST API, Requests |

## ⚙️ Machine Learning Workflow

1. **Data Collection:** Load the student dropout dataset using Pandas.
2. **Data Exploration:** Analyze dataset dimensions, missing values, and duplicate records.
3. **Data Preprocessing:** Handle missing numerical and categorical values.
4. **Feature Transformation:** Apply StandardScaler and OneHotEncoder.
5. **Model Training:** Train a Logistic Regression classification model.
6. **Model Evaluation:** Evaluate using Accuracy, Confusion Matrix, and Classification Report.
7. **Model Deployment:** Save the trained pipeline using Joblib.
8. **Prediction:** Integrate the model with FastAPI and Streamlit.

## 🧠 Machine Learning Algorithm

**Logistic Regression**

- Supervised Machine Learning algorithm.
- Used for binary classification.
- Predicts whether a student is likely to drop out or continue studying.
- Uses class weighting to handle class imbalance.

## 📂 Project Structure

```text
Student-Dropout-Risk-Prediction/
│
├── app.py
├── train.py
├── streamlit_app.py
├── student_dropout_risk_2026.csv
├── student_dropout_risk_2026_pipeline.pkl
└── README.md
```

## 🚀 Installation & Execution

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Student-Dropout-Risk-Prediction
```

### 2. Install Dependencies

```bash
pip install pandas numpy scikit-learn joblib fastapi uvicorn streamlit requests
```

### 3. Train the Machine Learning Model

```bash
python train.py
```

This generates the trained model file:

`student_dropout_risk_2026_pipeline.pkl`

### 4. Start the FastAPI Server

```bash
uvicorn app:app --reload
```

API documentation:

`http://127.0.0.1:8000/docs`

### 5. Run the Streamlit Application

Open another terminal:

```bash
streamlit run streamlit_app.py
```

## 📊 Model Evaluation

The model is evaluated using:

- Accuracy Score
- Confusion Matrix
- Classification Report
- Precision
- Recall
- F1-Score

## 🔮 Future Enhancements

- Experiment with advanced classification algorithms.
- Improve model performance through hyperparameter tuning.
- Implement feature importance and explainable AI.
- Develop student risk monitoring dashboards.
- Integrate early intervention and student support recommendations.

## 👩‍💻 Author

**Student Dropout Risk Prediction System**

Developed as a Machine Learning project to explore predictive analytics and practical ML deployment.

---

⭐ If you find this project useful, consider giving it a star!
