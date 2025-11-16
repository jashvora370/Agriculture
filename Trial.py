# ----------------------------------------------
# SMART CROP HEALTH & SOIL MONITORING SYSTEM
# ----------------------------------------------

import pandas as pd
import tkinter as tk
from tkinter import ttk, messagebox
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import matplotlib.pyplot as plt

# -----------------------
# Step 1: Load the dataset
# -----------------------
data = pd.read_csv("data_core.csv")

# Fill missing values (basic cleaning)
data.fillna(data.mean(numeric_only=True), inplace=True)
data.fillna("Unknown", inplace=True)

# -----------------------
# Step 2: Encode labels
# -----------------------
le_soil = LabelEncoder()
le_crop = LabelEncoder()
le_fert = LabelEncoder()

data["Soil Type"] = le_soil.fit_transform(data["Soil Type"])
data["Crop Type"] = le_crop.fit_transform(data["Crop Type"])
data["Fertilizer Name"] = le_fert.fit_transform(data["Fertilizer Name"])

# -----------------------
# Step 3: Prepare data
# -----------------------
X = data[["Temparature", "Humidity", "Moisture", "Nitrogen", "Potassium", "Phosphorous", "Soil Type", "Crop Type"]]
y = data["Fertilizer Name"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

# -----------------------
# Step 4: Train the model
# -----------------------
model = DecisionTreeClassifier()
model.fit(X_train, y_train)

# -----------------------
# Step 5: Create Tkinter window
# -----------------------
root = tk.Tk()
root.title("Smart Crop Health & Soil Monitor")
root.geometry("600x550")

tk.Label(root, text="Smart Crop Health & Soil Monitor", font=("Arial", 16, "bold")).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

# Input fields
labels = ["Temperature", "Humidity", "Moisture", "Nitrogen", "Potassium", "Phosphorous"]
entries = {}

for i, label in enumerate(labels):
    tk.Label(frame, text=label).grid(row=i, column=0, sticky="w", padx=10, pady=5)
    e = tk.Entry(frame)
    e.grid(row=i, column=1, padx=10, pady=5)
    entries[label] = e

tk.Label(frame, text="Soil Type").grid(row=0, column=2, padx=10)
soil_box = ttk.Combobox(frame, values=list(le_soil.classes_))
soil_box.grid(row=0, column=3, padx=10)
soil_box.set(le_soil.classes_[0])

tk.Label(frame, text="Crop Type").grid(row=1, column=2, padx=10)
crop_box = ttk.Combobox(frame, values=list(le_crop.classes_))
crop_box.grid(row=1, column=3, padx=10)
crop_box.set(le_crop.classes_[0])

# -----------------------
# Step 6: Functions
# -----------------------
def check_health(N, P, K, M):
    """Simple rule for soil health"""
    if 20 <= N <= 40 and 15 <= P <= 30 and 10 <= K <= 30 and 30 <= M <= 50:
        return "Good"
    elif 10 <= N <= 50 and 10 <= P <= 35:
        return "Moderate"
    else:
        return "Poor"

def predict():
    try:
        temp = float(entries["Temperature"].get())
        hum = float(entries["Humidity"].get())
        moist = float(entries["Moisture"].get())
        N = float(entries["Nitrogen"].get())
        K = float(entries["Potassium"].get())
        P = float(entries["Phosphorous"].get())
    except ValueError:
        messagebox.showerror("Error", "Please enter all numeric values.")
        return

    soil = soil_box.get()
    crop = crop_box.get()

    # Encode soil and crop
    soil_enc = le_soil.transform([soil])[0]
    crop_enc = le_crop.transform([crop])[0]

    pred = model.predict([[temp, hum, moist, N, K, P, soil_enc, crop_enc]])[0]
    fert_name = le_fert.inverse_transform([pred])[0]

    health = check_health(N, P, K, moist)

    result_label.config(
        text=f"Suggested Fertilizer: {fert_name}\nSoil Health: {health}",
        fg="green" if health == "Good" else "orange" if health == "Moderate" else "red"
    )

    # Show simple nutrient graph
    plt.bar(["N", "P", "K"], [N, P, K], color=["#4CAF50", "#FFB74D", "#64B5F6"])
    plt.title("NPK Levels")
    plt.ylabel("Value")
    plt.show()

# -----------------------
# Step 7: Output area
# -----------------------
tk.Button(root, text="Predict Fertilizer & Soil Health", command=predict, bg="green", fg="white").pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

tk.Label(root, text="Project by: Your Name | Mini Project (Python + Tkinter)", font=("Arial", 9)).pack(side="bottom", pady=10)

root.mainloop()
