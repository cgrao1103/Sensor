import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox

# Ultra-sensitive arousal classifier
def classify_arousal(eda):
    if eda < 0.015:
        return (1, "Flat Calm")
    elif eda < 0.050:
        return (2, "Gentle Ease")
    elif eda < 0.120:
        return (3, "Mellow Focus")
    elif eda < 0.250:
        return (4, "Watchful Stillness")
    elif eda < 0.400:
        return (5, "Soft Alertness")
    elif eda < 0.800:
        return (6, "Cognitive Engagement")
    elif eda < 1.500:
        return (7, "Stimulation Rising")
    else:
        return (8, "Heightened Response")

# Analyze last 10 EDA readings by minute
def detect_arousal_from_csv(file_path):
    try:
        df = pd.read_csv(file_path)
        eda_col = "eda_scl_usiemens"

        if eda_col not in df.columns or df[eda_col].dropna().empty:
            return "⚠️ No valid EDA data found."

        eda_values = df[eda_col].dropna().tail(10).tolist()
        timeline = "📊 Last 10-Minute Arousal Timeline (Ultra-Sensitive Mode):\n\n"
        for i, val in enumerate(eda_values):
            time_label = f"{i:02}:00"
            level, label = classify_arousal(val)
            timeline += f"{time_label} → {val:.4f} μS → Level {level}: {label}\n"

        return timeline

    except Exception as e:
        return f"❌ Error: {e}"

# GUI functions
def select_file_and_analyze():
    file_path = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
    if not file_path:
        return
    result = detect_arousal_from_csv(file_path)
    messagebox.showinfo("Arousal Report", result)

def main_gui():
    root = tk.Tk()
    root.title("Ultra-Sensitive EDA Arousal Viewer")
    root.geometry("440x160")

    label = tk.Label(root, text="📂 Choose a CSV to explore your last 10 minutes of arousal:")
    label.pack(pady=20)

    button = tk.Button(root, text="Select CSV File", command=select_file_and_analyze)
    button.pack()

    root.mainloop()

if __name__ == "__main__":
    main_gui()
