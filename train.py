
import joblib
import pandas as pd
import warnings

warnings.filterwarnings('ignore')

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

print("TRAINING STARTED")

# Load dataset
df = pd.read_csv("student_dropout_risk_2026.csv")

print("Dataset Shape:", df.shape)
print(df.head())
print(df.info())

print("Missing Values:")
print(df.isnull().sum())

print("Duplicates:", df.duplicated().sum())

# Separate features and target
x = df.drop("dropout", axis=1)
y = df["dropout"]

# Split dataset
x_train, x_test, y_train, y_test = train_test_split(
    x, y,
    test_size=0.3,
    random_state=42,
    stratify=y
)

# Identify columns
numeric_features = x.select_dtypes(
    include=['int64', 'float64']
).columns

categorical_features = x.select_dtypes(
    include=['object']
).columns

# Numerical preprocessing
num_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Categorical preprocessing
categorical_transformer = Pipeline([
    ("imputer", SimpleImputer(
        strategy="constant",
        fill_value="missing"
    )),
    ("onehot", OneHotEncoder(handle_unknown="ignore"))
])

# Preprocessor
preprocessor = ColumnTransformer([
    ("num", num_transformer, numeric_features),
    ("cat", categorical_transformer, categorical_features)
])

# Logistic Regression pipeline
LR_pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    ))
])

# Train model
print("Training model...")

LR_pipeline.fit(x_train, y_train)

# Predictions
y_pred = LR_pipeline.predict(x_test)

# Evaluation
acc = accuracy_score(y_test, y_pred)
cr = classification_report(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)

print("\nAccuracy:", acc * 100)
print("\nClassification Report:")
print(cr)

print("\nConfusion Matrix:")
print(cm)

# Save model
joblib.dump(
    LR_pipeline,
    "student_dropout_risk_2026_pipeline.pkl"
)

print("\nSaved: student_dropout_risk_2026_pipeline.pkl")
print("TRAINING COMPLETED")
