# ==============================================================
# SMART CANTEEN MANAGEMENT SYSTEM (FULL GUI)
# Developed by: Riya Arora
# ==============================================================

import os
import datetime
import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import sys

try:
    if sys.platform == "darwin":
        from tkmacosx import Button as tkButton
    else:
        from tkinter import Button as tkButton
except ImportError:
    from tkinter import Button as tkButton

os.makedirs("python", exist_ok=True)

def admin_gui():
    admin = tk.Tk()
    admin.title("👩‍💼 Admin Panel")
    admin.geometry("500x400")
    admin.config(bg="#f0f0f0")

    tk.Label(admin, text="ADMIN PANEL", font=("Arial", 16, "bold"), fg="#2e8b57", bg="#f0f0f0").pack(pady=10)

    def add_item():
        win = tk.Toplevel(admin)
        win.title("Add Food Item")
        win.geometry("350x250")
        tk.Label(win, text="Food Name:").pack(pady=5)
        name = tk.Entry(win)
        name.pack()
        tk.Label(win, text="Price:").pack(pady=5)
        price = tk.Entry(win)
        price.pack()
        tk.Label(win, text="Category:").pack(pady=5)
        cat = tk.Entry(win)
        cat.pack()

        def save():
            with open("python/menu.txt", "a") as f:
                f.write(f"{name.get()},{price.get()},{cat.get()}\n")
            messagebox.showinfo("Success", "Item Added Successfully!")
            win.destroy()

        tkButton(win, text="Add", command=save, bg="#2e8b57", fg="white").pack(pady=10)

    def view_menu():
        win = tk.Toplevel(admin)
        win.title("View Menu")
        win.geometry("400x300")
        tk.Label(win, text="📋 Menu Items", font=("Arial", 14, "bold")).pack(pady=10)
        text = tk.Text(win, width=50, height=15)
        text.pack()
        try:
            with open("python/menu.txt", "r") as file:
                text.insert(tk.END, file.read())
        except FileNotFoundError:
            text.insert(tk.END, "No menu file found!")

    def delete_item():
        win = tk.Toplevel(admin)
        win.title("Delete Item")
        win.geometry("350x200")
        tk.Label(win, text="Enter Food Name to Delete:").pack(pady=5)
        entry = tk.Entry(win)
        entry.pack()

        def delete():
            name = entry.get()
            try:
                with open("python/menu.txt", "r") as f:
                    lines = f.readlines()
                with open("python/menu.txt", "w") as f:
                    for line in lines:
                        if not line.lower().startswith(name.lower()):
                            f.write(line)
                messagebox.showinfo("Deleted", f"{name} removed successfully!")
                win.destroy()
            except FileNotFoundError:
                messagebox.showerror("Error", "Menu file not found!")

        tkButton(win, text="Delete", command=delete, bg="#b22222", fg="white").pack(pady=10)

    tkButton(admin, text="Add Item", command=add_item, bg="#2e8b57", fg="white", width=200, height=40).pack(pady=5)
    tkButton(admin, text="View Menu", command=view_menu, bg="#4682b4", fg="white", width=200, height=40).pack(pady=5)
    tkButton(admin, text="Delete Item", command=delete_item, bg="#b22222", fg="white", width=200, height=40).pack(pady=5)
    tkButton(admin, text="Exit", command=admin.destroy, bg="#696969", fg="white", width=200, height=40).pack(pady=10)
    admin.mainloop()

def student_gui(username):
    stu = tk.Tk()
    stu.title(f"🎓 Welcome {username}")
    stu.geometry("500x450")
    stu.config(bg="#f0f0f0")

    cart = []

    def view_menu():
        try:
            with open("python/menu.txt", "r") as f:
                items = [line.strip().split(",") for line in f]
            return items
        except FileNotFoundError:
            return []

    def show_menu():
        win = tk.Toplevel(stu)
        win.title("Menu")
        tk.Label(win, text="Available Items", font=("Arial", 14, "bold")).pack(pady=5)
        menu_box = tk.Listbox(win, width=50, height=15)
        menu_box.pack()
        for i, item in enumerate(view_menu(), 1):
            menu_box.insert(tk.END, f"{i}. {item[0]} - ₹{item[1]} ({item[2]})")

    def add_to_cart():
        win = tk.Toplevel(stu)
        win.title("Add to Cart")
        win.geometry("400x400")

        items = view_menu()

        tk.Label(win, text="📋 Available Menu", font=("Arial", 12, "bold")).pack(pady=5)
        menu_box = tk.Listbox(win, width=50, height=10)
        menu_box.pack()
        for i, item in enumerate(items, 1):
            menu_box.insert(tk.END, f"{i}. {item[0]} - ₹{item[1]} ({item[2]})")

        tk.Label(win, text="Enter Item Number:").pack(pady=5)
        entry = tk.Entry(win)
        entry.pack()
        tk.Label(win, text="Enter Quantity:").pack(pady=5)
        qty = tk.Entry(win)
        qty.pack()

        def add():
            try:
                i = int(entry.get()) - 1
                q = int(qty.get())
                name, price, cat = items[i]
                total = q * float(price)
                cart.append((name, float(price), q, total))
                messagebox.showinfo("Added", f"{name} x{q} added to cart!")
                win.destroy()
            except (ValueError, IndexError):
                messagebox.showerror("Error", "Invalid item number or quantity!")

        tkButton(win, text="Add to Cart", command=add, bg="#2e8b57", fg="white").pack(pady=10)


    def checkout():
        if not cart:
            messagebox.showerror("Empty", "No items in cart!")
            return
        total_amt = sum(i[3] for i in cart)
        gst = 0.05 * total_amt
        grand = total_amt + gst
        today = datetime.date.today()

        with open("python/orders.txt", "a") as f:
            for name, price, qty, total in cart:
                f.write(f"{username},{name},{qty},{total},{today}\n")

        messagebox.showinfo("Success", f"Order placed! Total ₹{grand:.2f}")
        cart.clear()

    tkButton(stu, text="View Menu", command=show_menu, bg="#4682b4", fg="white", width=200, height=40).pack(pady=5)
    tkButton(stu, text="Add to Cart", command=add_to_cart, bg="#2e8b57", fg="white", width=200, height=40).pack(pady=5)
    tkButton(stu, text="Checkout", command=checkout, bg="#b8860b", fg="white", width=200, height=40).pack(pady=5)
    tkButton(stu, text="Exit", command=stu.destroy, bg="#696969", fg="white", width=200, height=40).pack(pady=10)
    stu.mainloop()

def staff_gui():
    staff = tk.Tk()
    staff.title("👩‍🍳 Staff Panel")
    staff.geometry("500x400")
    staff.config(bg="#f0f0f0")

    def view_orders():
        win = tk.Toplevel(staff)
        win.title("All Orders")
        text = tk.Text(win, width=60, height=20)
        text.pack()
        try:
            with open("python/orders.txt", "r") as f:
                text.insert(tk.END, f.read())
        except FileNotFoundError:
            text.insert(tk.END, "No orders found!")

    def sales_graph():
        try:
            with open("python/orders.txt", "r") as f:
                data = [line.strip().split(",") for line in f]

            sales = {}
            for row in data:
                if len(row) == 5:
                    _, item, qty, _, _ = row
                    sales[item] = sales.get(item, 0) + int(qty)
                elif len(row) == 3:
                    pass  

            if not sales:
                messagebox.showinfo("Info", "No valid item-based sales data found!")
                return

            items = list(sales.keys())
            quantities = list(sales.values())

            plt.bar(items, quantities, color="skyblue")
            plt.title("Most Sold Food Items")
            plt.xlabel("Food Item")
            plt.ylabel("Quantity Sold")
            plt.xticks(rotation=30)
            plt.tight_layout()
            plt.show()
        except FileNotFoundError:
            messagebox.showerror("Error", "No sales data found!")


    tkButton(staff, text="View Orders", command=view_orders, bg="#2e8b57", fg="white", width=200, height=40).pack(pady=5)
    tkButton(staff, text="Sales Graph", command=sales_graph, bg="#4682b4", fg="white", width=200, height=40).pack(pady=5)
    tkButton(staff, text="Exit", command=staff.destroy, bg="#696969", fg="white", width=200, height=40).pack(pady=10)
    staff.mainloop()

def open_gui():
    win = tk.Tk()
    win.title("🍽️ Smart Canteen Management System")
    win.geometry("400x350")
    win.config(bg="#f0f0f0")

    tk.Label(win, text="SMART CANTEEN SYSTEM", font=("Arial", 16, "bold"), fg="#2e8b57", bg="#f0f0f0").pack(pady=10)
    tk.Label(win, text="Username:", bg="#f0f0f0").pack()
    user = tk.Entry(win)
    user.pack()
    tk.Label(win, text="Password:", bg="#f0f0f0").pack()
    pwd = tk.Entry(win, show="*")
    pwd.pack()
    tk.Label(win, text="User Type:", bg="#f0f0f0").pack()
    role = tk.StringVar(value="Student")
    tk.OptionMenu(win, role, "Admin", "Student", "Staff").pack()

    def signup_user():
        with open("python/users.txt", "a") as f:
            f.write(f"{user.get()},{pwd.get()},{role.get()}\n")
        messagebox.showinfo("Success", "Signup successful!")

    def login_user():
        try:
            with open("python/users.txt", "r") as f:
                for line in f:
                    u, p, r = line.strip().split(",")
                    if u == user.get() and p == pwd.get():
                        messagebox.showinfo("Welcome", f"Hello {r}!")
                        win.destroy()
                        if r.lower() == "admin":
                            admin_gui()
                        elif r.lower() == "student":
                            student_gui(u)
                        else:
                            staff_gui()
                        return
            messagebox.showerror("Error", "Invalid credentials!")
        except FileNotFoundError:
            messagebox.showerror("Error", "No users found!")

    tkButton(win, text="Login", command=login_user, bg="#2e8b57", fg="white", width=150, height=40).pack(pady=5)
    tkButton(win, text="Signup", command=signup_user, bg="#4682b4", fg="white", width=150, height=40).pack(pady=5)
    tkButton(win, text="Exit", command=win.destroy, bg="#b22222", fg="white", width=150, height=40).pack(pady=10)
    win.mainloop()

if __name__ == "__main__":
    print("🚀 Launching Smart Canteen GUI...")
    open_gui()
