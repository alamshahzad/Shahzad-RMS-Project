from app.src.filehandling.filemanager import FileManager
import json

class SignUp:

    def register(self):
        print("======================================================")
        print("         WELCOME TO CONVAS FOOD HUB                   ")
        print("======================================================")
        print("\n")
        print("   Create An Account \n")
        print("\n")

        while True:

            name = input("Name:   ")
            if not name.replace(" ", "").isalpha():
                print("Name should contain only alphabets.")

            elif len(name) < 3:
                print("Name must be at least 3 characters long")

            else:
                break
            

        while True:
            email = input("Email: ")
            if email.count("@") != 1:
                print("Email must contain exactly one @")
                continue

            username, domain = email.split("@")

            if username == "":
                print("Email cannot be empty before @")
                continue

            if username[0].isdigit():
                print("Email cannot start with a number")
                continue

            if "." not in domain:
                print("Invalid domain")
                continue

            fm = FileManager()
            data = fm.read_data()

            email_exists = False

            for user in data:
                if user.get("email") == email:
                    email_exists = True
                    break

                

            if email_exists:
                print("Email already registered")
                continue

            break

        while True:
            country = input("Country Name: ")
            if not country.replace(" ", "").isalpha():
                print("Country name should contain only alphabets")

            elif len(country) < 3:
                print("Country name must be at least 3 characters long")
            else:
                break

        while True:

            mobile = input("Mobile No: ")

            if not mobile.isdigit():
                print("Mobile Number Must Contain Only Digits")

            elif len(mobile) != 10:
                print("Mobile Number Must Be Exactly 10 Digits")

            elif mobile[0] == "0":
                print("Mobile Number Cannot Start With 0")

            else:
                break

        while True:
            password = input("Password: ")
            confirm_password = input("Confirm Password: ")

            if password != confirm_password:
                print("Password Does Not Match! Try Again.")
                continue

            if len(password) < 8:
                print("Password must be at least 8 characters")
                continue

            has_upper = False
            has_lower = False
            has_digit = False
            has_special = False

            for ch in password:

                if ch.isupper():
                    has_upper = True

                elif ch.islower():
                    has_lower = True

                elif ch.isdigit():
                    has_digit = True

                else:
                    has_special = True

            if not has_upper:
                print("Password must contain at least 1 Capital Letter")
                continue

            if not has_lower:
                print("Password must contain at least 1 Small Letter")
                continue

            if not has_digit:
                print("Password must contain at least 1 Number")
                continue

            if not has_special:
                print("Password must contain at least 1 Special Character")
                continue

            break

        user = {
            "name": name,
            "email": email,
            "country": country,
            "password": password
        }

        fm = FileManager()
        data = fm.read_data()
        data.append(user)
        fm.save_data(data)

        print("Registration is Successful.")




    