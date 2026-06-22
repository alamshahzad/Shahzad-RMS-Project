from app.src.domain.menu_list import Menu
from datetime import datetime
from app.src.filehandling.filemanager import FileManager
from app.src.domain.payment import Payment


class OrderPlace(Menu):

    def __init__(self):
        super().__init__()
        self.cart = []
        self.file_manager = FileManager()
        self.payment = Payment()

    def display_menu(self, menu_data):

        print("=" * 75)
        print(f"{'ID':<5}{'ITEM NAME':<40}{'HALF':<12}{'FULL':<12}")
        print("=" * 75)

        for item in menu_data:

            half_price = item.get("half", "      ")
            full_price = item.get("full", "      ")

            print(
                f"{item['id']:<5}"
                f"{item['name']:<40}"
                f"{str(half_price):<12}"
                f"{str(full_price):<12}"
            )

        print("=" * 75)

    def place_order(self):

        while True:

            print("====================================")
            print("            PLACE ORDER")
            print("====================================")

            print("1. Starters")
            print("2. Main Course")
            print("3. Snacks")
            print("4. Desserts")
            print("5. Beverages")
            print("6. Back")

            choice = int(input("Enter your choice: "))

            if choice == 1:
                self.order_starters()

            elif choice == 2:
                self.order_main_course()

            elif choice == 3:
                self.order_snacks()

            elif choice == 4:
                self.order_desserts()

            elif choice == 5:
                self.order_beverages()

            elif choice == 6:
                break

            else:
                print("Invalid Choice")

    def order_starters(self):

        while True:

            print("\n1. Veg")
            print("2. Non Veg")
            print("3. Back")

            choice = input("Enter Choice : ").strip()

            if choice == "1":
                food_type = "veg"
                break

            elif choice == "2":
                food_type = "non_veg"
                break

            elif choice == "3":
                return

            else:
                print("Invalid Choice")

        print("\n=================================")
        print("           STARTERS                ")
        print("===================================\n")

        self.display_menu(self.starters_data[food_type])

        dish_input = input("\nEnter Dish IDs (comma separated, 0 = Back): ").strip()

        if dish_input == "0":
            return

        try:
            dish_ids = [int(i.strip()) for i in dish_input.split(",")]
        except ValueError:
            print("Please Enter Valid Numeric IDs")
            return


        valid_items = []

        for item in self.starters_data[food_type]:
            if item["id"] in dish_ids:
                valid_items.append(item)

        if len(valid_items) == 0:
            print("No valid items selected")
            return


        for item in valid_items:

            print("\n" + "=" * 40)
            print(f"Selected Dish : {item['name']}")
            print(f"Half Price    : ₹{item['half']}")
            print(f"Full Price    : ₹{item['full']}")
            print("=" * 40)

            size = input("Half / Full : ").strip().lower()

            if size in ["h", "half"]:
                size = "half"
            elif size in ["f", "full"]:
                size = "full"
            else:
                print("Invalid Size")
                continue

            try:
                quantity = int(input("Quantity : "))
            except ValueError:
                print("Invalid Quantity")
                continue

            price = item[size]
            total = price * quantity

            self.cart.append({
                "name": item["name"],
                "price": price,
                "quantity": quantity,
                "total": total,
                "order_time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
            })

            print("\nItem Added Successfully")

    def order_main_course(self):
        while True:

            print("\n1. Veg")
            print("2. Non Veg")
            print("3. Back")

            choice = input("Enter Choice : ").strip()

            if choice == "1":
                food_type = "veg"
                break

            elif choice == "2":
                food_type = "non_veg"
                break

            elif choice == "3":
                return

            else:
                print("Invalid Choice")

        print("\n===================================")
        print("            MAIN COURSE              ")
        print("=====================================\n")

        self.display_menu(self.main_course_data[food_type])

        dish_input = input("\nEnter Dish IDs (comma separated, 0 = Back): ").strip()

        if dish_input == "0":
            return

        try:
            dish_ids = [int(i.strip()) for i in dish_input.split(",")]
        except ValueError:
            print("Please Enter Valid Numeric IDs")
            return

        valid_items = []

        for item_id in dish_ids:
            for item in self.main_course_data[food_type]:
                if item["id"] == item_id:
                    valid_items.append(item)
                    break

        if len(valid_items) == 0:
            print("No valid items selected")
            return

        for item in valid_items:

            print("\n" + "=" * 40)
            print(f"Selected Dish : {item['name']}")
            print(f"Half Price    : ₹{item['half']}")
            print(f"Full Price    : ₹{item['full']}")
            print("=" * 40)

            size = input("Half / Full : ").strip().lower()

            if size in ["h", "half"]:
                size = "half"
            elif size in ["f", "full"]:
                size = "full"
            else:
                print("Invalid Size")
                continue

            try:
                quantity = int(input("Quantity : "))
            except ValueError:
                print("Invalid Quantity")
                continue

            price = item[size]
            total = price * quantity

            self.cart.append({
                "name": item["name"],
                "price": price,
                "quantity": quantity,
                "total": total,
                "order_time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
            })

            print("\nItem Added Successfully")
            print("Name :", item["name"])
            print("Price :", price)
            print("Quantity :", quantity)
            print("Total :", total)

    def order_snacks(self):

        while True:

            print("\n1. Veg")
            print("2. Non Veg")
            print("3. Back")

            choice = input("Enter Choice : ").strip()

            if choice == "1":
                food_type = "veg"
                break

            elif choice == "2":
                food_type = "non_veg"
                break

            elif choice == "3":
                return

            else:
                print("Invalid Choice")

            print("\n====================================")
            print("               SNACKS                 ")
            print("======================================\n")

        self.display_menu(self.snacks_data[food_type])

        dish_input = input("\nEnter Dish IDs (comma separated, 0 = Back): ").strip()

        if dish_input == "0":
            return

        try:
            dish_ids = [int(i.strip()) for i in dish_input.split(",")]
        except ValueError:
            print("Please Enter Valid Numeric IDs")
            return

        valid_items = []

        for item_id in dish_ids:
            for item in self.snacks_data[food_type]:
                if item["id"] == item_id:
                    valid_items.append(item)
                    break

        if len(valid_items) == 0:
            print("No valid items selected")
            return

        for item in valid_items:

            print("\n" + "=" * 40)
            print(f"Selected Dish : {item['name']}")
            print(f"Half Price    : ₹{item['half']}")
            print(f"Full Price    : ₹{item['full']}")
            print("=" * 40)

            size = input("Half / Full : ").strip().lower()

            if size in ["h", "half"]:
                size = "half"
            elif size in ["f", "full"]:
                size = "full"
            else:
                print("Invalid Size")
                continue

            try:
                quantity = int(input("Quantity : "))
            except ValueError:
                print("Invalid Quantity")
                continue

            price = item[size]
            total = price * quantity

            self.cart.append({
                "name": item["name"],
                "price": price,
                "quantity": quantity,
                "total": total,
                "order_time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
            })

            print("\nItem Added Successfully")
            print("Name :", item["name"])
            print("Price :", price)
            print("Quantity :", quantity)
            print("Total :", total)

    def order_desserts(self):

        print("\n====================================")
        print("               DESSERTS               ")
        print("======================================\n")

        self.display_menu(self.desserts_data)

        dish_input = input("\nEnter Dessert IDs (comma separated, 0 = Back): ").strip()

        if dish_input == "0":
            return

        try:
            dish_ids = [int(i.strip()) for i in dish_input.split(",")]
        except ValueError:
            print("Please Enter Valid Numeric IDs")
            return

        valid_items = []

        for item_id in dish_ids:
            for item in self.desserts_data:
                if item["id"] == item_id:
                    valid_items.append(item)
                    break

        if len(valid_items) == 0:
            print("No valid items selected")
            return

        for item in valid_items:

            print("\n" + "=" * 40)
            print(f"Selected Dessert : {item['name']}")
            print(f"Price            : ₹{item['price']}")
            print("=" * 40)

            try:
                quantity = int(input("Quantity : "))
            except ValueError:
                print("Invalid Quantity")
                continue

            total = item["price"] * quantity

            self.cart.append({
                "name": item["name"],
                "price": item["price"],
                "quantity": quantity,
                "total": total,
                "order_time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
            })

            print("\nItem Added Successfully")
            print("Name :", item["name"])
            print("Price :", item["price"])
            print("Quantity :", quantity)
            print("Total :", total)

    def order_beverages(self):

        print("\n==========================================")
        print("             BEVERAGES                    ")
        print("==========================================\n")

        self.display_menu(self.beverages_data)

        dish_input = input("\nEnter Beverage IDs (comma separated, 0 = Back): ").strip()

        if dish_input == "0":
            return

        try:
            dish_ids = [int(i.strip()) for i in dish_input.split(",")]
        except ValueError:
            print("Please Enter Valid Numeric IDs")
            return

        valid_items = []

        for item_id in dish_ids:
            for item in self.beverages_data:
                if item["id"] == item_id:
                    valid_items.append(item)
                    break

        if len(valid_items) == 0:
            print("No valid items selected")
            return

        for item in valid_items:

            print("\n" + "=" * 40)
            print(f"Selected Beverage : {item['name']}")
            print(f"Price             : ₹{item['price']}")
            print("=" * 40)

            try:
                quantity = int(input("Quantity : "))
            except ValueError:
                print("Invalid Quantity")
                continue

            total = item["price"] * quantity

            self.cart.append({
                "name": item["name"],
                "price": item["price"],
                "quantity": quantity,
                "total": total,
                "order_time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
            })

            print("\nItem Added Successfully")
            print("Name :", item["name"])
            print("Price :", item["price"])
            print("Quantity :", quantity)
            print("Total :", total)

    def view_cart(self):

        print("\n====================================")
        print("            VIEW CART")
        print("======================================")

        if len(self.cart) == 0:
            print("Cart is Empty")
            return

        grand_total = 0

        print("=" * 76)
        print(f"{'NO':<5}{'ITEM NAME':<35}{'PRICE':<12}{'QTY':<10}{'TOTAL':<10}")
        print("=" * 76)

        for i, item in enumerate(self.cart, start=1):

            print(
                f"{i:<5}"
                f"{item['name']:<35}"
                f"{item['price']:<12}"
                f"{item['quantity']:<10}"
                f"{item['total']:<10}"
            )

            grand_total += item["total"]

        gst = grand_total * 0.18
        final_total = grand_total + gst

        print("=" * 76)

        print("\n" + "=" * 76)
        print(f"{'BILL SUMMARY':^76}")
        print("=" * 76)

        print(f"{'Food Amount':<50} ₹{grand_total:>10.2f}")
        print(f"{'GST @18%':<50} ₹{gst:>10.2f}")

        print("-" * 76)

        print(f"{'TOTAL PAYABLE':<50} ₹{final_total:>10.2f}")

        print("=" * 76)

    def remove_from_cart(self):

        print("\n====================================")
        print("         REMOVE FROM CART")
        print("======================================")

        if len(self.cart) == 0:
            print("Cart is Empty")
            return

        print("=" * 76)
        print(f"{'NO':<5}{'ITEM NAME':<35}{'PRICE':<12}{'QTY':<10}{'TOTAL':<10}")
        print("=" * 76)

        for i, item in enumerate(self.cart, start=1):

            print(
                f"{i:<5}"
                f"{item['name']:<35}"
                f"{item['price']:<12}"
                f"{item['quantity']:<10}"
                f"{item['total']:<10}"
            )

        print("=" * 76)

        try:
            item_no = int(input("\nEnter Item Number : "))
        except ValueError:
            print("Please Enter Valid Item Number")
            return

        if not (1 <= item_no <= len(self.cart)):
            print("Invalid Item Number")
            return

        selected_item = self.cart[item_no - 1]

        print(f"\nSelected Item : {selected_item['name']}")
        print(f"Current Quantity : {selected_item['quantity']}")

        try:
            remove_qty = int(input("Enter Quantity To Remove : "))
        except ValueError:
            print("Please Enter Valid Quantity")
            return

        if remove_qty <= 0:
            print("Quantity Must Be Greater Than 0")
            return

        if remove_qty >= selected_item["quantity"]:

            removed_item = self.cart.pop(item_no - 1)

            print("\n" + "=" * 50)
            print(f"{removed_item['name']} Removed Completely")
            print("=" * 50)

        else:

            selected_item["quantity"] -= remove_qty
            selected_item["total"] = (
            selected_item["price"] * selected_item["quantity"]
            )

            print("\n" + "=" * 50)
            print(f"{remove_qty} Quantity Removed")
            print(f"Remaining Quantity : {selected_item['quantity']}")
            print(f"Updated Total : ₹{selected_item['total']}")
            print("=" * 50)

    def save_order_history(self, order_item):

        orders = self.file_manager.read_orders()
        orders.append(order_item)
        self.file_manager.save_orders(orders)