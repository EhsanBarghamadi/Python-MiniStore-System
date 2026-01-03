from security_auth import get_username, get_password, get_birthdate, check_password_user
from datetime import datetime
import json

class Product:
    """Store details of a product, including name, price, and stock."""
    
    def __init__(self, name: str, price: float, stock: int, category: str | None = None) -> None:
        self.name = name
        self.price = price
        self.stock = stock
        self.category = category

    def __str__(self) -> str:
        return f"{self.name} - ${self.price} ::Category: {self.category}:: (Stock: {self.stock})"

class Store:
    """Manages a collection of products in the store."""
    
    def __init__(self) -> None:
        self.products = []

    def add_product(self, name: str, price: float, stock: int, category: str | None = None) -> None:
        new_product = Product(name, price, stock, category)
        self.products.append(new_product)

    def list_product(self) -> list:
        products_list = []
        for index, product in enumerate(self.products, start=1):
            products_list.append(f"[{index}] {product}")
        return products_list

    def find_product(self, product_name: str) -> tuple[bool , list[Product | str]]:
        return_find = []
        find = False
        if not product_name:
            return_find.append("\\(°_o)/¯ Product name cannot be empty.")
            return find, return_find
        for product_item in self.products:
            if product_name.lower() == product_item.name.lower():
                return_find.append(product_item)
                find = True
                return find, return_find
        else:
            return_find.append("🤔   Your product was not found in store")
            return find, return_find
   
    def list_category(self, category: str | None = None) -> tuple[bool, list]:
        category_list = []
        found = False
        if not category:
            category_list.append("\\(°_o)/¯ Category name cannot be empty.")
            return found, category_list
        category = category.strip().lower()
        for index, item in enumerate(self.products, start=1):
            if item.category and item.category.lower() == category.lower():
                category_list.append(f"[{index}] {item.name} - {item.price} (Stock: {item.stock})")
                found = True       
        if not found:
            category_list.append("¯\\(°_o)/¯  Unfortunately, the desired category was not found.")
        return found, category_list
    
    def remove_store(self, product_name:str, force:bool = False) -> bool:
        if not product_name:
            return False        
        for item_product in self.products:
            if item_product.name.lower() == product_name.lower():
                if force or item_product.stock == 0:
                    self.products.remove(item_product)
                    return True
        return False
    
class CartItem:
    """Represent a product in the shopping cart."""
    
    def __init__(self, product: Product, quantity: int) -> None:
        self.product = product
        self.quantity = quantity

    def __str__(self) -> str:
        return f"{self.product.name} (Number: {self.quantity})"

    def get_item_price(self) -> float:
        return self.product.price * self.quantity


class Cart:
    """Manage customer's cart items and total calculations."""
    
    def __init__(self) -> None:
        self.item = []
    
    def add_to_cart(self, product: Product, quantity: int) -> tuple[bool , str]:
        bool_result = False
        text_result = ""
        if quantity > product.stock:
            text_result = "❌   There is not enough stock of this product in the store."
            return bool_result, text_result 
        else:
            self.item.append(CartItem(product, quantity))
            product.stock -= quantity
            bool_result = True
            text_result = f"✅   Added {quantity} x {product.name} to cart."
            return bool_result, text_result

    def remove_from_cart(self, product_remove: Product, quantity_remove) -> tuple[ bool , str ]:
        result_remove = False
        text_remove = ""
        for i in self.item:
            if product_remove.name.lower() == i.product.name.lower():
                result_remove = True

                if quantity_remove == i.quantity:
                    i.product.stock += quantity_remove
                    self.item.remove(i)
                    text_remove = f"🗑️   Removed {product_remove.name} from cart."
                    return result_remove, text_remove
                
                elif quantity_remove < i.quantity:
                    i.product.stock += quantity_remove
                    i.quantity -= quantity_remove
                    result_remove = True
                    text_remove = f"🗑️  {quantity_remove} {i.product.name} were removed from the shopping cart."
                    return result_remove, text_remove
                else:
                    text_remove = "¯\\(°_o)/¯  There are not enough products in your cart."
                    return result_remove, text_remove
        else:
            text_remove = f"⚠️   Error: {product_remove.name} is not in your cart!"
            return result_remove, text_remove
                  

    def view_cart(self) -> tuple[ bool , list ]:
        list_view = []
        if not self.item:
            list_view.append("⚠️  Your cart is empty!")
            return False, list_view
        for index, item in enumerate(self.item):
            list_view.append(f"[{index}] {item}")
        return True, list_view

    def total_price(self) -> tuple[ float , list ]:
        result_text = []
        price_total = 0.0
        if not self.item:
            result_text.append("¯\\(°_o)/¯  There are no products in your cart.")
            return price_total, result_text
        for item in self.item:
            sum_item = item.get_item_price()
            result_text.append(f"- {item.product.name} x{item.quantity} => ${sum_item:.2f}")
            price_total += sum_item
        return price_total, result_text


# Start of the main program.
def main():
    store = Store()
    # Load previous data if available.
    try:
        with open("database.json", "r") as f:
            temp_data = json.load(f)
            admins_dict = temp_data.get("admins", {"admin": "1234"})
            customer_dict = temp_data.get("customers", {})
            products_list = temp_data.get("products", [])
            for item in products_list:
                store.add_product(item['name'], item['price'], item['stock'], item.get('category'))
    except (FileNotFoundError, json.JSONDecodeError):
        admins_dict = {"admin": "1234"}
        customer_dict = {}
        products_list = []

    # Save data in database.json
    def save_data():
        current_list_to_save = []
        for p in store.products:
            product_dict = vars(p)
            current_list_to_save.append(product_dict)
            
        all_data = {
            "admins": admins_dict,
            "customers": customer_dict,
            "products": current_list_to_save,
        }
        with open("database.json", "w") as f:
            json.dump(all_data, f, default=str)

    # Start of the main program loop
    while True:
        print("=================================\n🛍️   MINI STORE MANAGEMENT SYSTEM\n=================================\n")
        print("👋 Welcome! Please select your role:\n🟣  1. Store Manager\n🟢  2. Customer\n🟡  3. Exit Program\n😎  4. Super Admin\n")
        
        choice = input("⁉  Enter choice number : ").lower().replace(" ", "")
        
        match choice:
                        # Log in to the program as an admin.
                    case "1" | "storemanager":
                        print("\n--------------------------------\n🔐   Store Manager Login\n--------------------------------")
                        username = get_username()
                        password = get_password()
                        if username in admins_dict and admins_dict[username] == password:
                            print(f"\n✅   Login successful! Welcome {username}.")
                            print("n🔻  Available products:")                  
                            for p in store.list_product():
                                print(p)                                
                            while True:
                                print("--------------------------------\n📦   Add Products\n-------------------------------- ")
                                # Add product by admin
                                product_name = input("⏩   Enter product name(or 'done' to finish): ")
                                if product_name == "done":
                                    break
                                try:
                                    product_price = float(input("⏩   Enter product price: "))
                                    product_stock = int(input("⏩   Enter product stock quantity: "))
                                except:
                                    print("⚠️ Please enter the correct type. (product price) -> Float (quantity) -> integer .")
                                    continue
                                product_category = input("⏩   Please enter the category: ")
                                confirm = input(f"🔴   Are you sure about adding:\n '{product_name}' with price ${product_price} in category {product_category} and stock {product_stock}? (Y/N): ").lower()
                                if confirm in ["y", "ye", "yes", "are"]:
                                    store.add_product(product_name, product_price, product_stock,product_category)
                                    print(f"✅   Product added: {product_name} - ${product_price} (Stock: {product_stock})")
                                    save_data()
                                    continue
                                else:
                                    continue
                        else:
                            print("❌   Login failed! Please try again or return to main menu.")
                            continue

                    #Log in to the program as an customer.
                    case "2" | "customer":
                        flag_customer = True
                        while True:
                            if not flag_customer:
                                flag_customer = True
                                break
                            username = get_username()
                            password = get_password()
                            time_login = datetime.now()
                            if username in customer_dict:
                                if customer_dict[username]["password"] == password:
                                        print(f"\n✅   Login successful! Welcome {username}")
                                        cart = Cart()
                                        customer_dict[username]["last_login"] = time_login
                                        save_data()
                                else:
                                        print("\n❌   Login failed! Please try again.")
                                        input("Press Enter to return to menu...")
                                        continue
                            else:
                                customer_dict[username] = {
                                    "password": password,
                                    "last_login": time_login,
                                    "history": []
                                }
                                cart = Cart()
                                save_data()
                                print("\n🎇   Your new account has been created.")

                            while True:
                                print("--------------------\n🛍️   CUSTOMER PORTAL\n--------------------")
                                print("👋   Hello, dear customer!\n\n🔻  Available products:")  
                                for p in store.list_product():
                                    print(p)
                                print("--------------------\n🔷  What would you like to do?\n\n🔴  1. View product categories\n⚫  2. Add item to cart \n🟤  3. Remove item from cart\n🟣  4. View cart\n🟢  5. Checkout\n🟠  6. Return to main menu\n--------------------\n")
                                choice_customer = input("🔺  Enter choice number: ")
                                match choice_customer:
                                    # View product categories
                                    case "1":
                                        category = input("Please enter your desired category: ")
                                        result, list_category = store.list_category(category)
                                        for _ in list_category:
                                                print(_)
                                        input("Press Enter to return to menu...")
                                        continue 
                                    # Add item to cart by customer. 
                                    case "2":
                                        while True:
                                                if _ == True:
                                                    break
                                                product_name = input("🔸  Enter product name: ")
                                                result, result_find = store.find_product(product_name)
                                                if not result:
                                                    print(result_find)
                                                    input("Press Enter to return to menu...")
                                                    continue
                                                else:
                                                    try:
                                                        product_quantity = int(input("Enter quantity: "))
                                                    except:
                                                            print("\\(°_o)/¯ The entered format is not valid.")
                                                            input("Press Enter to return to menu...")
                                                            continue
                                                    result_bool, result_add = cart.add_to_cart(result_find[0], product_quantity)
                                                    print(result_add)
                                                    input("Press Enter to return to menu...")
                                                    break          
                                    # Remove item from cart by customer.
                                    case "3":
                                            while True:
                                                product_remove = input("Which product are you removing from the shopping cart? ")
                                                try:
                                                    quantity_remove = int(input("How many products should I remove from the cart? "))
                                                    break
                                                except:
                                                    print("\\(°_o)/¯ The entered format is not valid.")
                                                    input("Press Enter to return to menu...")
                                                    continue
                                            result_find, result_text = store.find_product(product_remove)
                                            if not result_find:
                                                    print(result_text)
                                            else:
                                                bool_remove, str_remove = cart.remove_from_cart(result_find[0], quantity_remove)
                                                print(str_remove)
                                            input("Press Enter to return to menu...")
                                            continue
                                    #  View cart by customer.
                                    case "4":
                                            print("\n🛒   Your cart:")
                                            status, cart_items = cart.view_cart()
                                            for item in cart_items:
                                                    print(item)
                                            input("\nPress Enter to return to menu...")
                                            continue                                       
                                # Checkout by customer    
                                    case "5":
                                            if not cart.item:
                                                print("🛒 Your cart is empty!")
                                                input("Press Enter to return to menu...")
                                            else:
                                                print("🧾   Final Checkout:")
                                                float_result, list_result = cart.total_price()
                                                for _ in list_result:
                                                        print(_)
                                                print(f"💳   Total amount due: ${float_result}")
                                                print("🎉   Thank you for shopping with us!")
                                                input("\nPress Enter to return to menu...")
                                                customer_dict[username]["history"].append(list_result)
                                                for item in store.products:
                                                    if item.stock == 0:
                                                        store.remove_store(item.name)
                                                save_data()
                                                cart = Cart()
                                                input("\nPress Enter to return to menu...")
                                                continue
                                    # Returning to main menu
                                    case "6":
                                        print("🔄   Returning to main menu...")
                                        input("\nPress Enter to return to menu...")
                                        flag_customer = False
                                        break
                    # Exit the program
                    case "3" | "exitprogram":
                        print("\n👋 Goodbye! See you next time.")
                        break
                    # Log in to the program as an super admin.
                    case "4":
                        super_username = get_username()
                        super_password = get_password()
                        if super_username == "SuperAdmin" and super_password == "SuperAdmin":
                            print("\n" + "="*30 + "\n" + "="*30 +"\n😎  WeLcOmE SuPeR AdMiN 😎\n" +"="*30 + "\n" + "="*30 +"\n")
                            while True:
                                print("\n--------------------\n> 1. Add a new admin\n> 2. View the username history list\n> 3. Remove the product\n> 4. Add product\n> 5. Exit to Main Menu\n--------------------\n")
                                choice_admin = input("⁉  Enter choice number(or exit): ").lower().replace(" ", "")
                                if choice_admin == "5" or choice_admin == "exit":
                                    break                                
                                match choice_admin:
                                    # Add a new admin
                                    case "1":
                                        print("\n--------------------\n🔷Add new admin🔷\n--------------------\n")
                                        user_new_admin = get_username()
                                        pass_new_admin = get_password()
                                        birth_year, birth_month, birth_day = get_birthdate()
                                        final_score, filter_text = check_password_user(user_new_admin, pass_new_admin, birth_year)
                                        print("\n--------------------")
                                        for index, item in enumerate(filter_text):
                                            print(f"[{index}] - {item}")

                                        print(f"\n final_score = {final_score}")
                                        print("\n--------------------\n")
                                        confirm = input(f"🔴   Are you sure you want to add a new admin?? (Y/N): ").lower()
                                        if confirm in ["y", "ye", "yes", "are"]:
                                            admins_dict[user_new_admin] = pass_new_admin
                                            print(f"✅   New admin added successfully.")
                                            save_data()
                                            input("Press Enter to return to menu...")
                                            continue
                                        else:
                                            input("Press Enter to return to menu...")
                                            continue
                                    # View the username history list
                                    case "2":
                                        for username, info in customer_dict.items():
                                            print(f"👤 username: {username}")
                                            print(f"🕒 Last user login : {info['last_login']}")
                                            print(f"🛒 Checkout user: {(info['history'])}")
                                            print("-" * 20)
                                        input("Press Enter to return to menu...")
                                        continue
                                    # Remove the product
                                    case "3":
                                        choice = input("🗑️  Enter the name of the product you want to remove from the stor: ")
                                        bool_choice, output_choice = store.find_product(choice)
                                        if not bool_choice:
                                            for _ in output_choice:
                                                print(_)
                                                input("Press Enter to return to menu...")
                                                continue
                                        else:
                                            for item in output_choice:
                                                result = store.remove_store(item.name, True)
                                                if result:
                                                    print("✅  Your product has been removed.")
                                                    input("Press Enter to return to menu...")
                                                    continue
                                                else:
                                                    print("🤒  A strange error has occurred.")
                                                    input("Press Enter to return to menu...")
                                                    continue
                                    # Add product by super admin
                                    case "4":
                                        for p in store.list_product():
                                            print(p)                                
                                        while True:
                                            print("--------------------------------\n📦   Add Products\n-------------------------------- ")
                                            product_name = input("⏩   Enter product name(or 'done' to finish): ")
                                            if product_name == "done":
                                                break
                                            try:
                                                product_price = float(input("⏩   Enter product price: "))
                                                product_stock = int(input("⏩   Enter product stock quantity: "))
                                            except:
                                                print("⚠️ Please enter the correct type. (product price) -> Float (quantity) -> integer .")
                                                continue
                                            product_category = input("⏩   Please enter the category: ")
                                            confirm = input(f"🔴   Are you sure about adding:\n '{product_name}' with price ${product_price} in category {product_category} and stock {product_stock}? (Y/N): ").lower()
                                            if confirm in ["y", "ye", "yes", "are"]:
                                                store.add_product(product_name, product_price, product_stock,product_category)
                                                print(f"✅   Product added: {product_name} - ${product_price} (Stock: {product_stock})")
                                                save_data()
                                                continue
                                            else:
                                                continue
                        else:
                            print("\n❌   Login failed! Please try again.")
                            input("Press Enter to return to menu...")
                            continue

if __name__ == "__main__":
    main()