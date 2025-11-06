# ==============================================================
# SMART CANTEEN MANAGEMENT SYSTEM 
# Developed by: Riya Arora
# Features Covered:
# ✅ User Signup/Login 
# ✅ Admin Panel for Menu Management 
# ✅ Student Panel for Food Ordering
# ==============================================================

# ======== MODULE 1: USER AUTHENTICATION SYSTEM ========

def signup():
    """Register a new user"""
    print("\n📝 SIGNUP FORM")
    username = input("Enter username: ")
    password = input("Enter password: ")
    user_type = input("Enter user type (Admin/Student/Staff): ")

    # Save user details in a text file
    with open("Python/users.txt", "a") as file:
        file.write(f"{username},{password},{user_type}\n")

    print("✅ Signup successful!\n")


def login():
    """Login and verify user credentials"""
    print("\n🔐 LOGIN FORM")
    username = input("Enter username: ")
    password = input("Enter password: ")

    try:
        with open("Python/users.txt", "r") as file:
            for line in file:
                user, pwd, utype = line.strip().split(",")
                if user == username and pwd == password:
                    print(f"\n✅ Login successful! Welcome, {utype}.")
                    return utype, username   # ✅ Return both
    except FileNotFoundError:
        print("⚠️ No users found! Please sign up first.")
        return None, None

    print("❌ Invalid credentials!\n")
    return None, None


# ======== MODULE 2: MENU MANAGEMENT SYSTEM (ADMIN PANEL) ========

def add_item():
    """Add new food item"""
    print("\n➕ Add New Food Item")
    name = input("Enter food name: ")
    price = input("Enter price: ")
    category = input("Enter category (Snacks/Drinks/Main Course): ")

    with open("Python/menu.txt", "a") as file:
        file.write(f"{name},{price},{category}\n")

    print(f"✅ {name} added to the menu successfully!\n")


def view_menu():
    """Display all food items"""
    print("\n📋 Current Menu Items:")
    try:
        with open("Python/menu.txt", "r") as file:
            items = file.readlines()
            if not items:
                print("⚠️ No items in the menu yet!")
            else:
                for line in items:
                    name, price, category = line.strip().split(",")
                    print(f"- {name} | ₹{price} | {category}")
    except FileNotFoundError:
        print("⚠️ Menu file not found! Please add items first.")


def update_item():
    """Update price of an existing food item"""
    print("\n✏️ Update Food Item Price")
    item_to_update = input("Enter food name to update price: ")
    found = False
    lines = []

    try:
        with open("Python/menu.txt", "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("⚠️ Menu file not found!")
        return

    with open("Python/menu.txt", "w") as file:
        for line in lines:
            name, price, category = line.strip().split(",")
            if name.lower() == item_to_update.lower():
                new_price = input(f"Enter new price for {name}: ")
                file.write(f"{name},{new_price},{category}\n")
                found = True
                print(f"✅ Updated price for {name} successfully!")
            else:
                file.write(line)

    if not found:
        print("❌ Item not found in menu!")


def delete_item():
    """Delete a food item"""
    print("\n🗑️ Delete Food Item")
    item_to_delete = input("Enter food name to delete: ")
    found = False

    try:
        with open("Python/menu.txt", "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("⚠️ Menu file not found!")
        return

    with open("Python/menu.txt", "w") as file:
        for line in lines:
            name, price, category = line.strip().split(",")
            if name.lower() != item_to_delete.lower():
                file.write(line)
            else:
                found = True

    if found:
        print(f"✅ {item_to_delete} removed from menu!")
    else:
        print("❌ Item not found!")


def admin_panel():
    """Admin control panel"""
    while True:
        print("\n=== 🧑‍💼 ADMIN PANEL ===")
        print("1. Add Food Item")
        print("2. View Menu")
        print("3. Update Food Item Price")
        print("4. Delete Food Item")
        print("5. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_item()
        elif choice == "2":
            view_menu()
        elif choice == "3":
            update_item()
        elif choice == "4":
            delete_item()
        elif choice == "5":
            print("👋 Logging out of Admin Panel...")
            break
        else:
            print("❌ Invalid choice! Try again.")


# ======== MODULE 3: STUDENT PANEL ========

def view_menu_student():
    """View menu for student"""
    print("\n📋 Available Menu:")
    try:
        with open("Python/menu.txt", "r") as file:
            items = file.readlines()
            if not items:
                print("⚠️ No items available!")
                return []
            menu = []
            for idx, line in enumerate(items, 1):
                name, price, category = line.strip().split(",")
                print(f"{idx}. {name} - ₹{price} ({category})")
                menu.append((name, float(price), category))
            return menu
    except FileNotFoundError:
        print("⚠️ Menu file not found!")
        return []


def student_panel(username):
    """Student ordering system"""
    cart = []
    while True:
        print("\n=== 🎓 STUDENT PANEL ===")
        print("1. View Menu")
        print("2. Place Order")
        print("3. View Cart")
        print("4. Checkout")
        print("5. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            menu = view_menu_student()

        elif choice == "2":
            menu = view_menu_student()
            if not menu:
                continue
            try:
                item_no = int(input("Enter item number to order: "))
                qty = int(input("Enter quantity: "))
                if 1 <= item_no <= len(menu):
                    name, price, category = menu[item_no - 1]
                    total = price * qty
                    cart.append((name, price, qty, total))
                    print(f"✅ Added {qty} x {name} to your cart.")
                else:
                    print("❌ Invalid item number!")
            except ValueError:
                print("❌ Please enter valid numbers.")

        elif choice == "3":
            if not cart:
                print("🛒 Your cart is empty!")
            else:
                print("\n🧾 Your Cart:")
                for item in cart:
                    print(f"{item[0]} x {item[2]} = ₹{item[3]}")
                total_amt = sum(i[3] for i in cart)
                print(f"Total Amount (so far): ₹{total_amt}")

        elif choice == "4":
            if not cart:
                print("⚠️ No items in cart!")
                continue
            total_amt = sum(i[3] for i in cart)
            gst = 0.05 * total_amt
            grand_total = total_amt + gst
            print("\n💳 Checkout Summary:")
            for item in cart:
                print(f"{item[0]} x {item[2]} = ₹{item[3]}")
            print(f"\nSubtotal: ₹{total_amt}")
            print(f"GST (5%): ₹{gst:.2f}")
            print(f"Grand Total: ₹{grand_total:.2f}")
            print("✅ Order placed successfully!")

            with open("orders.txt", "a") as file:
                file.write(f"{username},{grand_total}\n")

            cart.clear()

        elif choice == "5":
            print("👋 Logging out of Student Panel...")
            break
        else:
            print("❌ Invalid choice!")
def view_all_orders():
    """View all orders placed by students"""
    print("\n🧾 ALL ORDERS RECORD:")
    try:
        with open("orders.txt", "r") as file:
            orders = file.readlines()
            if not orders:
                print("⚠️ No orders found!")
                return
            for line in orders:
                username, total = line.strip().split(",")
                print(f"👤 {username} | 💰 Total: ₹{total}")
    except FileNotFoundError:
        print("⚠️ No orders file found yet!")


def mark_order_status():
    """Mark an order as Prepared or Delivered"""
    print("\n🍲 UPDATE ORDER STATUS")
    username = input("Enter student username: ")
    status = input("Enter status (Prepared/Delivered): ")

    # Append to a status file
    with open("order_status.txt", "a") as file:
        file.write(f"{username},{status},{datetime.date.today()}\n")

    print(f"✅ Order for {username} marked as '{status}'.")


def view_daily_sales():
    """Calculate total daily sales"""
    total_sales = 0
    try:
        with open("orders.txt", "r") as file:
            for line in file:
                _, total = line.strip().split(",")
                total_sales += float(total)
        print(f"\n📊 Total Sales for Today: ₹{total_sales:.2f}")
    except FileNotFoundError:
        print("⚠️ No sales data available yet!")


def staff_panel():
    """Staff panel for managing orders"""
    while True:
        print("\n=== 👩‍🍳 STAFF PANEL ===")
        print("1. View All Orders")
        print("2. Mark Order Status (Prepared/Delivered)")
        print("3. View Daily Sales Report")
        print("4. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            view_all_orders()
        elif choice == "2":
            mark_order_status()
        elif choice == "3":
            view_daily_sales()
        elif choice == "4":
            print("👋 Logging out of Staff Panel...")
            break
        else:
            print("❌ Invalid choice! Try again.")

# ======== MAIN PROGRAM ========

def main():
    """Main Program to connect all modules"""
    while True:
        print("\n=== 🍽️ SMART CANTEEN MANAGEMENT SYSTEM ===")
        print("1. Signup")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            signup()
        elif choice == "2":
            user_type, username = login()
            if user_type == "Admin":
                admin_panel()
            elif user_type == "Student":
                student_panel(username)   
            elif user_type == "Staff":
                staff_panel() 
            else:
                print("⚠️ Invalid user type or login failed.")
        elif choice == "3":
            print("🚪 Exiting Smart Canteen System... Goodbye!")
            break
        else:
            print("❌ Invalid choice! Try again.")

main()
