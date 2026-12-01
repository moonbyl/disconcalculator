import tkinter as tk

# 1. Make the main window
window = tk.Tk()
window.title("Discount Calculator")
window.geometry("400x350")

# 2. Function to calculate the final price
def calculate():
    price = float(price_box.get())        # get the price number
    discount = float(discount_box.get())  # get the discount number

    amount_off = price * discount / 100   # how much money is taken off
    final_price = price - amount_off      # price after the discount

    result.config(text=f"Final price: Rp {final_price:.0f}")

# 3. Text and input box for the price
tk.Label(window, text="Original Price (Rp):", font=("Arial", 14)).pack(pady=(30, 5))
price_box = tk.Entry(window, font=("Arial", 14))
price_box.pack()

# 4. Text and input box for the discount
tk.Label(window, text="Discount (%):", font=("Arial", 14)).pack(pady=(15, 5))
discount_box = tk.Entry(window, font=("Arial", 14))
discount_box.pack()

# 5. Calculate button
tk.Button(window, text="Calculate", font=("Arial", 14), command=calculate).pack(pady=20)

# 6. Text that shows the result
result = tk.Label(window, text="", font=("Arial", 14))
result.pack()

# 7. Run the program
window.mainloop()