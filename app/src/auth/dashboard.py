from app.src.auth.signup import SignUp
from app.src.auth.login import LogIn

class Dashboard:

    def home_page(self):

        while True:
            print("=================================================")
            print("               CONVAS FOOD HUB                   ")
            print("=================================================\n")

            print("            WELCOME TO OUR RESTAURANT             \n")
            

            print("1. LogIn With User ID ")
            print("2. SignUp For New Registeration ")
            print("3. Exit ")

            choice = input("Enter your Choice: ").strip()

            if not choice.isdigit():
                print("Please Enter Numbers Only")
                continue

            choice = int(choice)

            if choice == 1:
                login = LogIn()
                login.login()

            elif choice == 2:
                signup = SignUp()
                signup.register()

            elif choice == 3:
                print("Thanks for Visiting Our Restaurant ")
                break

            else:
                print("Invalid Choice! Please Try Again")


