import tkinter as tk

def calc_bmi():
    # گرفتن مقدارها از Entry
    h = float(entry_height.get())
    w = float(entry_weight.get())
    h = h / 100  
    bmi = w / (h * h)

    # دسته‌بندی
    if bmi < 18.5:
        status = "لاغر"
    elif bmi < 25:
        status = "مناسب"
    elif bmi < 30:
        status = "اضافه وزن"
    else:
        status = "چاق"

    # نمایش نتیجه روی Canvas
    canvas.delete("all")  # پاک کردن متن قبلی
    canvas.create_text(150, 70,
                       text=f"your BMI is: {round(bmi,2)} ({status})",
                       font=("Arial", 14))

# پنجره
root = tk.Tk()
root.title("BMI Calculator")

# Label و Entry برای قد
lbl_height = tk.Label(root, text="قد (cm):", font=("Arial", 12))
lbl_height.pack()
entry_height = tk.Entry(root, width=10)
entry_height.pack()

# Label و Entry برای وزن
lbl_weight = tk.Label(root, text="وزن (kg):", font=("Arial", 12))
lbl_weight.pack()
entry_weight = tk.Entry(root, width=10)
entry_weight.pack()

# Canvas برای نمایش نتیجه
canvas = tk.Canvas(root, width=300, height=150, bg="lightyellow")
canvas.pack()

# دکمه برای محاسبه
btn = tk.Button(root, text="Calculate BMI", command=calc_bmi)
btn.pack()

root.mainloop()
