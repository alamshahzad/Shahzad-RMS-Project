from app.src.domain.add_item import Add_Item
from app.src.domain.add_item import Remove_Item
from app.src.domain.add_item import Update_Item
from app.src.domain.place_order import OrderPlace
from app.src.domain.menu_list import Menu
from datetime import datetime
from app.src.filehandling.filemanager import FileManager

class Admin(Add_Item, Remove_Item, Update_Item, OrderPlace):
    def __init__(self):
        super().__init__()
        self.file_manager = FileManager()


    def admin_menu(self):
        while True:
            print("========================================================")
            print("                   ADMIN DASHBOARD                      ")
            print("========================================================\n")
            print("\n")
            print("1.Menu Managment")
            print("2.Order Management")
            print("3.Analysis Report")
            print("4.Logout")

            choice = int(input("Enter your Choice: "))


            if choice == 1:
                self.menu_managment()

            elif choice == 2:
                self.order_managment()
            elif choice == 3:
                self.analysis_report()

            elif choice == 4:
                print("logout")
                break
            
    def menu_managment(self):
        while True:
            print("\n")
            print("==================================")
            print("           Menu Managment         ")
            print("==================================\n")
            print("1.Show Menu")
            print("2.Add item")
            print("3.Remove item")
            print("4.update item")
            print("5.Back")

            choice = int(input("Enter Choice: "))

            if choice == 1:
                menu = Menu()
                menu.menu_list()
            elif choice == 2:
                self.add_item()

            elif choice == 3:
                self.remove_item()

            elif choice == 4:
                self.update_item()

            elif choice == 5:
                break
            else:
                print("ivalid choice!")

    def order_managment(self):

        while True:

            print("\n")
            print("=============================================")
            print("                ORDER MANAGMENT              ")
            print("=============================================")
            print("\n")
        
            print("1.Place Order")
            print("2.View Cart")
            print("3.Remove from cart")
            print("4.Generate Bill")
            print("5.Back")

            choice = int(input("Enter Choice: "))

            if choice == 1:
                self.place_order()

            elif choice == 2:
                self.view_cart()

            elif choice == 3:
                self.remove_from_cart()

            elif choice == 4:
                self.generate_bill()

            elif choice == 5:
                break

            else:
                print("Invalid Choice!")

    def generate_bill(self):

        print("\n====================================")
        print("            FINAL BILL                ")
        print("======================================\n")

        if len(self.cart) == 0:
            print("Cart is empty")
            return

        subtotal = 0
        order_items = []

        for item in self.cart:

            print(f"{item['name']} x {item['quantity']} = ₹{item['total']}")
            subtotal += item["total"]

            order_items.append(item)

        gst = subtotal * 0.18
        final_total = subtotal + gst

        print("\n------------------------------------")
        print(f"Subtotal     : ₹{subtotal:.2f}")
        print(f"GST (18%)    : ₹{gst:.2f}")
        print(f"Final Total  : ₹{final_total:.2f}")
        print("--------------------------------------")

    
        self.save_order_history({
            "items": order_items,
            "subtotal": subtotal,
            "gst": gst,
            "final_total": final_total,
            "time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
        })

        self.payment.payment_mode(final_total)
        self.cart.clear()

    def analysis_report(self):

        while True:

            orders = self.file_manager.read_orders()

            print("\n====================================")
            print("          ANALYSIS REPORT             ")
            print("======================================\n")

            print("1. Total Orders")
            print("2. Total Revenue")
            print("3. Most Ordered Item")
            print("4. View Order History")
            print("5. Back")

            choice = input("Enter Choice : ")

            if choice == "1":

                print("\n====================================")
                print(f"Total Orders : {len(orders)}")
                print("====================================")

            elif choice == "2":

                revenue = 0

                for order in orders:
                    revenue += order["final_total"]

                print("\n====================================")
                print(f"Total Revenue : ₹{revenue:.2f}")
                print("====================================")

            elif choice == "3":

                item_count = {}

                for order in orders:

                    for item in order["items"]:

                        name = item["name"]

                        if name in item_count:
                            item_count[name] += item["quantity"]
                        else:
                            item_count[name] = item["quantity"]

                if len(item_count) == 0:
                    print("No Items Found")
                    continue

                most_ordered = max(item_count, key=item_count.get)

                print("\n====================================")
                print(f"Most Ordered Item : {most_ordered}")
                print(f"Quantity Sold     : {item_count[most_ordered]}")
                print("====================================")

            elif choice == "4":

                if len(orders) == 0:
                    print("No Orders Found")
                    continue

                print("\n====================================")
                print("         ORDER HISTORY")
                print("====================================")

                for order_no, order in enumerate(orders, start=1):

                    print("\n" + "=" * 60)
                    print(f"Order No : {order_no}")
                    print(f"Time     : {order['time']}")
                    print("=" * 60)

                    for item in order["items"]:

                        print(
                            f"{item['name']} | Qty : {item['quantity']} | Total : ₹{item['total']}"
                        )

                    print("-" * 60)
                    print(f"Subtotal    : ₹{order['subtotal']:.2f}")
                    print(f"GST         : ₹{order['gst']:.2f}")
                    print(f"Final Total : ₹{order['final_total']:.2f}")
                    print("=" * 60)

            elif choice == "5":
                break

            else:
                print("Invalid Choice")


        

        





