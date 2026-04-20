import tkinter as tk
from tkinter import messagebox
import numpy as np
import joblib

# Load trained model
model = joblib.load("model.pkl")

# Encode manually (same as training)
def encode_inputs(g, m, e, area):
    gender = 1 if g == "Male" else 0
    married = 1 if m == "Yes" else 0
    education = 1 if e == "Graduate" else 0
    
    if area == "Urban":
        property_area = 2
    elif area == "Semiurban":
        property_area = 1
    else:
        property_area = 0
        
    return gender, married, education, property_area

# Prediction function
def predict():
    try:
        g, m, e, area = encode_inputs(
            gender_var.get(),
            married_var.get(),
            education_var.get(),
            area_var.get()
        )

        data = np.array([[
            g,
            m,
            e,
            float(income.get()),
            float(coincome.get()),
            float(loanamt.get()),
            float(term.get()),
            int(credit.get()),
            area
        ]])

        result = model.predict(data)

        if result[0] == 1:
            messagebox.showinfo("Result", "Loan Approved ✅")
        else:
            messagebox.showinfo("Result", "Loan Rejected ❌")

    except:
        messagebox.showerror("Error", "Invalid Input")

# GUI Window
root = tk.Tk()
root.title("Loan Approval Prediction")
root.geometry("400x600")

tk.Label(root, text="Loan Prediction System", font=("Arial", 16)).pack(pady=10)

# Dropdowns
gender_var = tk.StringVar(value="Male")
married_var = tk.StringVar(value="Yes")
education_var = tk.StringVar(value="Graduate")
area_var = tk.StringVar(value="Urban")

tk.Label(root, text="Gender").pack()
tk.OptionMenu(root, gender_var, "Male", "Female").pack()

tk.Label(root, text="Married").pack()
tk.OptionMenu(root, married_var, "Yes", "No").pack()

tk.Label(root, text="Education").pack()
tk.OptionMenu(root, education_var, "Graduate", "Not Graduate").pack()

tk.Label(root, text="Property Area").pack()
tk.OptionMenu(root, area_var, "Urban", "Semiurban", "Rural").pack()

# Entry fields
def create_entry(label):
    tk.Label(root, text=label).pack()
    entry = tk.Entry(root)
    entry.pack()
    return entry

income = create_entry("Applicant Income")
coincome = create_entry("Coapplicant Income")
loanamt = create_entry("Loan Amount")
term = create_entry("Loan Term")
credit = create_entry("Credit History (1/0)")

# Button
tk.Button(root, text="Predict", command=predict, bg="green", fg="white").pack(pady=20)

root.mainloop()