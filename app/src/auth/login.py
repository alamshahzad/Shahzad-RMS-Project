from app.src.filehandling.filemanager import FileManager
from app.src.domain.admin_menu import Admin
from getpass import getpass
import json

class LogIn:
    def login(self):
        print("\n=========================================================")
        print("             WELCOME TO CONVAS FOOD HUB                  ")
        print("===========================================================")
        print("\n")
        print("   SignIn Account \n")

        email = input("Email: ")
        password = getpass("Password: ")

        fm = FileManager()
        users = fm.read_data()


        for user in users:
            if user.get("email") == email and user.get("password") == password:
                print("login successfully.")
                admin = Admin()
                admin.admin_menu()
                break
        else:
            print("Invalid Email or Password. Try Again.")


       





