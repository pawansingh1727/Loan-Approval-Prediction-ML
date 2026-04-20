import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
import joblib

# Load data
df = pd.read_csv("loan_data.csv")

# Encode categorical data
le = LabelEncoder()
cols = ['Gender','Married','Education','Property_Area','Loan_Status']

for col in cols:
    df[col] = le.fit_transform(df[col])

# Split data
X = df.drop('Loan_Status', axis=1)
y = df['Loan_Status']

# Train model
model = LogisticRegression()
model.fit(X, y)

# Save model
joblib.dump(model, "model.pkl")

print("Model trained and saved!")