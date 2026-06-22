class Payment:

    def payment_mode(self, total_amount):

        while True:

            print("\n====================================")
            print("            PAYMENT MODE")
            print("====================================")
            print(f"Total Amount : ₹{total_amount}")

            print("1. Cash")
            print("2. UPI")
            print("3. Card")
            print("4. Cancel Payment")

            choice = input("Enter Choice: ")

            if choice == "1":

                print("\nPayment Successful (Cash)")
                print("Order Confirmed Successfully")
                break

            elif choice == "2":

                while True:

                    upi_id = input("Enter UPI ID : ").strip()

                    if upi_id.count("@") != 1:
                        print("UPI ID must contain exactly one @")
                        continue

                    username, bank = upi_id.split("@")

                    if username == "":
                        print("Username cannot be empty")
                        continue

                    if not username.replace(".", "").isalnum():
                        print("Username should contain only alphabets and numbers")
                        continue

                    if bank == "":
                        print("Bank handle cannot be empty")
                        continue

                    print("\nProcessing Payment...")
                    print("Payment Successful (UPI)")
                    print("Order Confirmed Successfully")
                    return

            elif choice == "3":

                while True:

                    card_holder = input("Card Holder Name : ")

                    if not card_holder.replace(" ", "").isalpha():
                        print("Name should contain alphabets only")
                        continue

                    if len(card_holder) < 3:
                        print("Name must be at least 3 characters long")
                        continue

                    break

                while True:

                    card_number = input("Card Number : ")

                    if not card_number.isdigit():
                        print("Card number should contain digits only")
                        continue

                    if len(card_number) != 16:
                        print("Card number must be exactly 16 digits")
                        continue

                    break

                while True:

                    cvv = input("Enter CVV : ")

                    if not cvv.isdigit():
                        print("CVV should contain digits only")
                        continue

                    if len(cvv) != 3:
                        print("CVV must be exactly 3 digits")
                        continue

                    break

                print("\nProcessing Payment...")
                print("Payment Successful (Card)")
                print("Order Confirmed Successfully")
                break

            elif choice == "4":

                print("Payment Cancelled")
                break

            else:

                print("Invalid Choice")