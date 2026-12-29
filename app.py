import tkinter as tk
from tkinter import messagebox
from models import Policy
import config

def calculate_policy():
    holder = holder_entry.get().strip()
    age_text = age_entry.get().strip()
    coverage_text = coverage_entry.get().strip()

    if not holder or not age_text or not coverage_text:
        messagebox.showwarning("Ескерту", "Барлық өрістерді толтырыңыз!")
        return

    try:
        age = int(age_text)
        coverage = float(coverage_text)
    except ValueError:
        messagebox.showerror("Қате", "Жасы мен сақтандыру сомасы сан болуы тиіс!")
        return

    if age <= 0 or coverage <= 0:
        messagebox.showerror("Қате", "Жасы мен сомасы 0-ден үлкен болуы керек!")
        return

    try:
        policy = Policy(holder, age, coverage)
        premium = policy.premium(config.BASE_RATE)
    except ValueError as err:
        messagebox.showerror("Қате", str(err))
        return

    result_label.config(
        text=f"✔ Жарна сомасы: {premium:,.2f} ₸",
        fg="#15803d"
    )
    history_list.insert(
        tk.END,
        f"{policy} → жарна: {premium:,.2f} ₸ (ставка: {config.BASE_RATE}%)"
    )

    holder_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    coverage_entry.delete(0, tk.END)
    holder_entry.focus()

root = tk.Tk()
root.title("Сақтандыру калькуляторы — insurance-calc (20-нұсқа)")
root.geometry("500x440")
root.resizable(False, False)

tk.Label(root, text="Сақтандыру жарнасын есептеу", font=("Arial", 14, "bold")).pack(pady=(12, 2))
tk.Label(
    root,
    text=f"Базалық мөлшерлеме (config.BASE_RATE): {config.BASE_RATE}%",
    font=("Arial", 10),
    fg="#374151"
).pack(pady=2)

form = tk.LabelFrame(root, text="Полис деректері (Policy)", padx=15, pady=10)
form.pack(fill="x", padx=25, pady=10)

tk.Label(form, text="Аты-жөні (holder):").grid(row=0, column=0, sticky="w", pady=5)
holder_entry = tk.Entry(form, width=26)
holder_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(form, text="Жасы (age):").grid(row=1, column=0, sticky="w", pady=5)
age_entry = tk.Entry(form, width=26)
age_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(form, text="Сақтандыру сомасы (₸):").grid(row=2, column=0, sticky="w", pady=5)
coverage_entry = tk.Entry(form, width=26)
coverage_entry.grid(row=2, column=1, padx=10, pady=5)

tk.Button(
    form,
    text="Жарнаны есептеу",
    command=calculate_policy,
    bg="#2563eb",
    fg="white",
    width=22
).grid(row=3, column=0, columnspan=2, pady=10)

result_label = tk.Label(root, text="", font=("Arial", 11, "bold"))
result_label.pack(pady=4)

history_frame = tk.LabelFrame(root, text="Қосылған полистер", padx=10, pady=5)
history_frame.pack(fill="both", expand=True, padx=25, pady=(5, 15))

history_list = tk.Listbox(history_frame, height=6)
history_list.pack(fill="both", expand=True)

root.mainloop()
