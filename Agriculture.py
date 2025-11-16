import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------
# Function to load dataset
# ---------------------------
def load_dataset():
    global data
    try:
        file_path = filedialog.askopenfilename(title="Select Dataset (CSV file)",
                                               filetypes=[("CSV files", "*.csv")])
        if file_path:
            data = pd.read_csv(file_path)
            messagebox.showinfo("Success", "Dataset loaded successfully!")
            print("\n✅ Dataset Columns:\n", list(data.columns))
        else:
            messagebox.showwarning("Warning", "No file selected.")
    except Exception as e:
        messagebox.showerror("Error", f"Error loading dataset:\n{e}")

# ---------------------------
# Function to analyze soil health
# ---------------------------
def analyze_soil_health():
    try:
        # Check available nutrient columns
        nutrients = [col for col in ["N", "P", "K", "Nitrogen", "Phosphorus", "Potassium"] if col in data.columns]

        if len(nutrients) < 1:
            messagebox.showerror("Error", "Nutrient columns not found in dataset!")
            return

        avg_nutrients = data[nutrients].mean()
        print("\nAverage Nutrient Values:")
        print(avg_nutrients)

        # Soil quality analysis based on average values
        nitrogen = avg_nutrients.get("N", avg_nutrients.get("Nitrogen", 0))
        phosphorus = avg_nutrients.get("P", avg_nutrients.get("Phosphorus", 0))
        potassium = avg_nutrients.get("K", avg_nutrients.get("Potassium", 0))

        if nitrogen > 20 and phosphorus > 10 and potassium > 15:
            comment = "Soil quality is GOOD — balanced nutrient levels."
        elif nitrogen < 10 or phosphorus < 5 or potassium < 10:
            comment = "Soil quality is POOR — nutrients are below optimal levels."
        else:
            comment = "Soil quality is MODERATE — requires improvement in some nutrients."

        messagebox.showinfo("Soil Health Report", comment)

    except Exception as e:
        messagebox.showerror("Error", f"Error analyzing soil health:\n{e}")


def plot_graphs():
    try:
        nutrients = [col for col in ["N", "P", "K", "Nitrogen", "Phosphorus", "Potassium"] if col in data.columns]

        if len(nutrients) < 1:
            messagebox.showerror("Error", "Nutrient columns not found in dataset!")
            return

        # 1️Bar chart - average nutrient levels
        avg_values = data[nutrients].mean()
        avg_values.plot(kind="bar", color=["green", "orange", "blue"], title="Average Nutrient Levels (N, P, K)")
        plt.ylabel("Average Value")
        plt.xlabel("Nutrients")
        plt.tight_layout()
        plt.show()

        # 2️ Line chart - first 30 samples
        sample_data = data[nutrients].head(30)
        sample_data.plot(kind="line", marker="o", title="Nutrient Trends (First 30 Samples)", figsize=(10, 5))
        plt.ylabel("Nutrient Level")
        plt.xlabel("Sample Index")
        plt.tight_layout()
        plt.show()

        # 3️ Pie chart - nutrient composition
        avg_values.plot(kind="pie", autopct="%1.1f%%", startangle=90, title="Nutrient Composition", figsize=(6, 6))
        plt.ylabel("")
        plt.show()

    except Exception as e:
        messagebox.showerror("Error", f"Error plotting graphs:\n{e}")



# ---------------------------
# Tkinter GUI setup
# ---------------------------
root = tk.Tk()
root.title("🌾 Agriculture Data Analyzer")
root.geometry("500x400")
root.configure(bg="#E8F0F2")

title = tk.Label(root, text="AI-Based Crop & Soil Data Analysis", bg="#E8F0F2", fg="#2F4F4F", font=("Arial", 16, "bold"))
title.pack(pady=20)

btn_load = tk.Button(root, text="📂 Load Dataset", command=load_dataset, width=25, bg="#8FBC8F", fg="white", font=("Arial", 12))
btn_load.pack(pady=10)

btn_analyze = tk.Button(root, text="🔍 Analyze Soil Health", command=analyze_soil_health, width=25, bg="#4682B4", fg="white", font=("Arial", 12))
btn_analyze.pack(pady=10)

btn_plot = tk.Button(root, text="📊 Show Graphs", command=plot_graphs, width=25, bg="#6A5ACD", fg="white", font=("Arial", 12))
btn_plot.pack(pady=10)

btn_exit = tk.Button(root, text="❌ Exit", command=root.destroy, width=25, bg="#CD5C5C", fg="white", font=("Arial", 12))
btn_exit.pack(pady=20)

root.mainloop()
