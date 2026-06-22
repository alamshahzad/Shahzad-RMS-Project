from app.src.domain.menu_list import Menu


class Add_Item(Menu):

    def add_item(self):
        print("=====================================================")
        print("                   ADD ITEMS                         ")
        print("=====================================================\n")
        print("1.Starters")
        print("2.Main Course")
        print("3.Snacks")
        print("4.Desserts")
        print("5.Beverages")
        print("6.Back")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            self.add_starters()

        elif choice == 2:
            self.add_main_course()

        elif choice == 3:
            self.add_snacks()

        elif choice == 4:
            self.add_desserts()

        elif choice == 5:
            self.add_beverages()

        elif choice == 6:
            return

        else:
            print("Invalid choice.")

    def add_starters(self):
        food_type = input("Veg / Non Veg: ").lower().replace(" ", "_")
        
        if food_type not in ["veg", "non_veg"]:
            print("Invalid Food Type")
            return
        
        item = {
            "id": int(input("Dish ID: ")),
            "name": input("Dish Name: "),
            "half": int(input("Half Price: ")),
            "full": int(input("Full Price: "))
            }
        self.starters_data[food_type].append(item)
        print("Starter Added Successfully.")

    def add_main_course(self):

        food_type = input("Veg / Non Veg : ").lower().replace(" ", "_")

        if food_type not in ["veg", "non_veg"]:
            print("Invalid Food Type")
            return
        
        item = {
            "id": int(input("Dish ID: ")),
            "name": input("Dish Name : "),
            "half": int(input("Half Price : ")),
            "full": int(input("Full Price : "))
        }

        self.main_course_data[food_type].append(item)

        print("Main Course Added Successfully")

    def add_snacks(self):

        food_type = input("Veg / Non Veg : ").lower().replace(" ", "_")
        
        if food_type not in ["veg", "non_veg"]:
            print("Invalid Food Type")
            return
        
        item = {
            "id": int(input("Dish ID: ")),
            "name": input("Dish Name : "),
            "half": int(input("Half Price : ")),
            "full": int(input("Full Price : "))
        }

        self.snacks_data[food_type].append(item)
        print("Snacks Added Successfully")

    def add_desserts(self):

        
        item = {
            "id": int(input("Dish ID: ")),
            "name": input("Dessert Name : "),
            "price": int(input("Price : ")),
        }

        self.desserts_data.append(item)
        print("Desserts Added Successfully")

    def add_beverages(self):

        item = {
            "id": int(input("Dish ID: ")),
            "name": input("Drink Name : "),
            "price": int(input("Price : "))
        }

        self.beverages_data.append(item)

        print("Beverage Added Successfully")


class Remove_Item(Menu):

    def remove_item(self):

        print("=====================================================")
        print("                 REMOVE ITEMS                        ")
        print("=====================================================")

        print("1. Starters")
        print("2. Main Course")
        print("3. Snacks")
        print("4. Desserts")
        print("5. Beverages")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            self.remove_starters()

        elif choice == 2:
            self.remove_main_course()

        elif choice == 3:
            self.remove_snacks()

        elif choice == 4:
            self.remove_desserts()

        elif choice == 5:
            self.remove_beverages()

        else:
            print("Invalid Choice")

    def remove_starters(self):

        food_type = input("Veg / Non Veg : ").lower()
        item_id = int(input("Enter Dish ID : "))

        for item in self.starters_data[food_type]:
            if item["id"] == item_id:
                self.starters_data[food_type].remove(item)
                print("Starter Removed Successfully")
                return

        print("Item Not Found")

    def remove_main_course(self):

        food_type = input("Veg / Non Veg : ").lower()
        item_id = int(input("Enter Dish ID : "))

        for item in self.main_course_data[food_type]:
            if item["id"] == item_id:
                self.main_course_data[food_type].remove(item)
                print("Main Course Removed Successfully")
                return

        print("Item Not Found")

    def remove_snacks(self):

        food_type = input("Veg / Non Veg : ").lower()
        item_id = int(input("Enter Dish ID : "))

        for item in self.snacks_data[food_type]:
            if item["id"] == item_id:
                self.snacks_data[food_type].remove(item)
                print("Snack Removed Successfully")
                return

        print("Item Not Found")

    def remove_desserts(self):

        item_id = int(input("Enter Dessert ID : "))

        for item in self.desserts_data:
            if item["id"] == item_id:
                self.desserts_data.remove(item)
                print("Dessert Removed Successfully")
                return

        print("Item Not Found")

    def remove_beverages(self):

        item_id = int(input("Enter Beverage ID : "))

        for item in self.beverages_data:
            if item["id"] == item_id:
                self.beverages_data.remove(item)
                print("Beverage Removed Successfully")
                return

        print("Item Not Found")


class Update_Item(Menu):

    def update_item(self):

        print("=====================================================")
        print("                 UPDATE ITEMS                        ")
        print("=====================================================")

        print("1. Starters")
        print("2. Main Course")
        print("3. Snacks")
        print("4. Desserts")
        print("5. Beverages")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            self.update_starters()

        elif choice == 2:
            self.update_main_course()

        elif choice == 3:
            self.update_snacks()

        elif choice == 4:
            self.update_desserts()

        elif choice == 5:
            self.update_beverages()

        else:
            print("Invalid Choice")

    def update_starters(self):

        food_type = input("Veg / Non Veg : ").lower()
        item_id = int(input("Enter Dish ID : "))

        for item in self.starters_data[food_type]:

            if item["id"] == item_id:

                item["name"] = input("New Dish Name : ")
                item["half"] = int(input("New Half Price : "))
                item["full"] = int(input("New Full Price : "))

                print("Starter Updated Successfully")
                return

        print("Item Not Found")

    def update_main_course(self):

        food_type = input("Veg / Non Veg : ").lower()
        item_id = int(input("Enter Dish ID : "))

        for item in self.main_course_data[food_type]:

            if item["id"] == item_id:

                item["name"] = input("New Dish Name : ")
                item["half"] = int(input("New Half Price : "))
                item["full"] = int(input("New Full Price : "))

                print("Main Course Updated Successfully")
                return

        print("Item Not Found")

    def update_snacks(self):

        food_type = input("Veg / Non Veg : ").lower()
        item_id = int(input("Enter Dish ID : "))

        for item in self.snacks_data[food_type]:

            if item["id"] == item_id:

                item["name"] = input("New Dish Name : ")
                item["half"] = int(input("New Half Price : "))
                item["full"] = int(input("New Full Price : "))

                print("Snack Updated Successfully")
                return

        print("Item Not Found")

    def update_desserts(self):

        item_id = int(input("Enter Dessert ID : "))

        for item in self.desserts_data:

            if item["id"] == item_id:

                item["name"] = input("New Dessert Name : ")
                item["price"] = int(input("New Price : "))

                print("Dessert Updated Successfully")
                return

        print("Item Not Found")

    def update_beverages(self):

        item_id = int(input("Enter Beverage ID : "))

        for item in self.beverages_data:

            if item["id"] == item_id:

                item["name"] = input("New Beverage Name : ")
                item["price"] = int(input("New Price : "))

                print("Beverage Updated Successfully")
                return

        print("Item Not Found")
