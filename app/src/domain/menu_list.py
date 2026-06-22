class Menu:

    def __init__(self):
        self.starters_data= {

    "veg": [
        {"id": 1, "name": "Paneer Tikka", "half": 120, "full": 200},
        {"id": 2, "name": "Manchurian", "half": 80, "full": 150},
        {"id": 3, "name": "Spring Roll", "half": 99, "full": 180}
    ],

    "non_veg": [
        {"id": 4, "name": "Chicken Manchurian", "half": 120, "full": 200},
        {"id": 5, "name": "Chicken Tikka", "half": 150, "full": 299},
        {"id": 6, "name": "Chicken Kabab", "half": 180, "full": 350},
        {"id": 7, "name": "Chicken Spring Roll", "half": 160, "full": 300}
    ]
}
        
        self.main_course_data = {

    "veg": [
        {"id": 1, "name": "Mix Veg Curry", "half": 100, "full": 180},
        {"id": 2, "name": "Aloo Gobi Masala", "half": 90, "full": 160},
        {"id": 3, "name": "Dum Aloo", "half": 100, "full": 180},
        {"id": 4, "name": "Dal Makhani", "half": 120, "full": 200},
        {"id": 5, "name": "Shahi Paneer", "half": 160, "full": 280},
        {"id": 6, "name": "Kadhai Paneer", "half": 150, "full": 250},
        {"id": 7, "name": "Matar Mushroom", "half": 180, "full": 250},
        {"id": 8, "name": "Paneer Bhurji", "half": 150, "full": 300}
    ],

    "non_veg": [
        {"id": 9, "name": "Chicken Dum Biryani", "half": 180, "full": 320},
        {"id": 10, "name": "Chicken Handi", "half": 160, "full": 300},
        {"id": 11, "name": "Chicken Sweet & Sour", "half": 140, "full": 230},
        {"id": 12, "name": "Butter Chicken", "half": 220, "full": 450},
        {"id": 13, "name": "Chicken Fried", "half": 180, "full": 350}
    ]
}
        self.snacks_data = {

    "veg": [
        {"id": 1, "name": "Dahi Bhalla", "half": 100, "full": 190},
        {"id": 2, "name": "Gol Gappa or Pani Puri", "half": 60, "full": 100},
        {"id": 3, "name": "Chat Papri", "half": 80, "full": 150},
        {"id": 4, "name": "Garlic Bread and Pizza", "half": 160, "full": 300},
        {"id": 5, "name": "Noodles", "half": 110, "full": 200},
        {"id": 6, "name": "Momos", "half": 110, "full": 200}
    ],

    "non_veg": [
        {"id": 7, "name": "Egg Roll", "half": 40, "full": 70},
        {"id": 8, "name": "Chicken Momos", "half": 160, "full": 300},
        {"id": 9, "name": "Chicken Noodles", "half": 160, "full": 300},
        {"id": 10, "name": "Egg Noodles", "half": 140, "full": 260}
    ]
}
        self.desserts_data = [

    {"id": 1, "name": "Gulab Jamun", "price": 60},
    {"id": 2, "name": "Rasgulla", "price": 50},
    {"id": 3, "name": "Rasmalai", "price": 80},
    {"id": 4, "name": "Ice Cream Vanilla", "price": 70},
    {"id": 5, "name": "Ice Cream Chocolate", "price": 80},
    {"id": 6, "name": "Ice Cream Butterscotch", "price": 80},
    {"id": 7, "name": "Brownie", "price": 120},
    {"id": 8, "name": "Chocolate Brownie with Ice Cream", "price": 180},
    {"id": 9, "name": "Fruit Custard", "price": 90},
    {"id": 10, "name": "Kheer", "price": 70},
    {"id":11, "name": "gajar ka halwa", "price": 500},
    {"id":12, "name": "Choco Caramel Tart [1 Piece]", "price": 150},
    {"id":13, "name": "Chocolate Cupcake", "price": 130},
    {"id":14, "name": "Chocolate Mousse Jar", "price": 160},
    {"id":15, "name": "moong daal halwa", "price": 160}

    ]
        
        self.beverages_data = [
            {"id":1, "name": "virgin mojito", "price": 350},
            {"id":2, "name": "fruit punch", "price": 350},
            {"id":3, "name": "flavoured Iced teas", "price": 350},
            {"id":4, "name": "virgin mary", "price": 350},
            {"id":5, "name": "perrier", "price": 350},
            {"id":6, "name": "red bull", "price": 250},
            {"id":7, "name": "canned juices", "price": 350},
            {"id":8, "name": "soda (600ml)", "price": 100},
            {"id":9, "name": "water bottle (1ltr)", "price": 40},
            {"id":10, "name": "lime soda juice", "price": 50},
            {"id":11, "name": "cold coffee", "price": 99},
            {"id":12, "name": "milkshakes", "price": 99},
            {"id":13, "name": "coke", "price": 99},
            {"id":14, "name": "green tea", "price": 50},
            {"id":15, "name": "masala tea", "price": 40},
            {"id":16, "name": "ginger tea", "price": 50},
            {"id":17, "name": "lemon tea", "price": 30},
        ]

    def menu_list(self):
        while True:
            print("\n=============================================\n")
            print("         WELCOME TO OUR FOOD MENU              ")
            print("===============================================")
            print("\n")
            print("         Taste That Brings You Back            ")
            print("\n")

            print("1.Starters")
            print("2.Main Course")
            print("3.Snacks")
            print("4.Desserts")
            print("5.Beverages")
            print("6.Back")

            choice = int(input("Enter your choice: "))

            if choice == 1:
                self.starters()

            elif choice == 2:
                self.main_course()

            elif choice == 3:
                self.snacks()

            elif choice == 4:
                self.desserts()

            elif choice == 5:
                self.beverages()

            elif choice == 6:
                break

            else:
                print("Invalid choice! ")

    def starters(self):
        print("\n=================================================")
        print("                 STARTERS MENU                     ")
        print("===================================================")
        print("\n")
        print("VEG ITEMS")
        print(f"{'ID':<5}{'DISH NAME':<25}{'HALF':<10}{'FULL':<10}")
        print("-" * 50)

        for item in self.starters_data["veg"]:
            print(f"{item['id']:<5}{item['name']:<25}{item['half']:<10}{item['full']:<10}")

        print("\nNON VEG ITEMS")
        print(f"{'ID':<5}{'DISH NAME':<25}{'HALF':<10}{'FULL':<10}")
        print("-" * 50)

        for item in self.starters_data["non_veg"]:
            print(f"{item['id']:<5}{item['name']:<25}{item['half']:<10}{item['full']:<10}")
        
    def main_course(self):
        print("====================================================")
        print("                  MAIN COURSE MENU                  ")
        print("====================================================")
        print("\n")
        print("VEG ITEMS")
        print(f"{'ID':<5}{'DISH NAME':<25}{'HALF':<10}{'FULL':<10}")
        print("-" * 50)
        for item in self.main_course_data["veg"]:
            print(f"{item['id']:<5}{item['name']:<25}{item['half']:<10}{item['full']:<10}")

        print("NON VEG ITEMS\n")
        print(f"{'ID':<5}{'DISH NAME':<25}{'HALF':<10}{'FULL':<10}")
        print("-" * 50)

        for item in self.main_course_data["non_veg"]:
            print(f"{item['id']:<5}{item['name']:<25}{item['half']:<10}{item['full']:<10}")
        

            
    def snacks(self):
        print("====================================================")
        print("                  SNACKS MENU                       ")
        print("====================================================")
        print("\n")
        print("VEG ITEMS")
        print(f"{'ID':<5}{'DISH NAME':<25}{'HALF':<10}{'FULL':<10}")
        print("-" * 50)

        for item in self.snacks_data["veg"]:
            print(f"{item['id']:<5}{item['name']:<25}{item['half']:<10}{item['full']:<10}")

            

        print("NON VEG ITEMS")
        print(f"{'ID':<5}{'DISH NAME':<25}{'HALF':<10}{'FULL':<10}")
        print("-" * 50)

        for item in self.snacks_data["non_veg"]:
             print(f"{item['id']:<5}{item['name']:<25}{item['half']:<10}{item['full']:<10}")
            

    def desserts(self):
        print("====================================================")
        print("                  DESSERTS MENU                     ")
        print("====================================================")
        print("\n")
        print(f"{'ID':<5}{'DESSERT NAME':<40}{'PRICE':<10}")
        print("-" * 55)

        for item in self.desserts_data:
            print(f"{item['id']:<5}{item['name']:<40}{item['price']:<10}")

    def beverages(self):
        print("====================================================")
        print("                  BEVERAGES MENU                    ")
        print("====================================================")
        print("\n")
        print(f"{'ID':<5}{'BEVERAGE NAME':<40}{'PRICE':<10}")
        print("-" * 55)

        for item in self.beverages_data:
            print(f"{item['id']:<5}{item['name']:<40}{item['price']:<10}")



            





        
        
              
