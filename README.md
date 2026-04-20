# 🏦 Loan Approval Prediction ML Project

## 📌 Overview

This project uses Machine Learning to predict whether a loan application should be **approved or rejected** based on applicant details such as income, credit history, and property area.

It also includes a **GUI application (Tkinter)** for user-friendly interaction.

---

## 🚀 Features

* ✅ Predict loan approval status (Approved / Rejected)
* 🖥️ User-friendly GUI using Tkinter
* 📊 Machine Learning model (Logistic Regression)
* 📁 Real dataset used for training
* ⚡ Fast and simple predictions

---

## 🛠️ Technologies Used

* Python
* Scikit-learn
* Pandas
* NumPy
* Tkinter

---

## 📂 Project Structure

```
loan-approval-ml/
│
├── app.py                # GUI Application
├── train_model.py        # Model training script
├── loan_data.csv         # Dataset
├── model.pkl             # Trained model
├── README.md             # Project documentation
└── .gitignore
```

---

## 📊 Dataset Description

The dataset includes the following features:

* Gender
* Married
* Education
* ApplicantIncome
* CoapplicantIncome
* LoanAmount
* Loan_Amount_Term
* Credit_History
* Property_Area

Target:

* Loan_Status (Approved / Not Approved)

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```
git clone https://github.com/pawansingh1727/Loan-Approval-Prediction-ML.git
cd Loan-Approval-Prediction-ML
```

### 2. Install Dependencies

```
pip install pandas scikit-learn joblib
```

---

## ▶️ How to Run

### Step 1: Train Model

```
python train_model.py
```

### Step 2: Run GUI App

```
python app.py
```

---

## 🖥️ GUI Preview

* Input applicant details
* Click **Predict**
* View result (Approved ✅ / Rejected ❌)

*(You can add screenshots here)*

---

## 📈 Model Used

* Logistic Regression
* Simple and effective for classification problems

---

## 🎯 Future Improvements

* Add Random Forest / Decision Tree
* Improve accuracy with larger dataset
* Convert to web app using Streamlit
* Add user login system

---

## 👨‍💻 Author

Pawan Singh

---

## ⭐ Acknowledgment

This project is created for learning purposes and academic submission.

---
