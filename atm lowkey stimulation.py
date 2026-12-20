#lists are the main crucial part in this atm stimulation project learn len,append ,f string and for loops
#also incudes statements and conditions importantly

balance="10000"
pin="2468"
history=[]

print("WELCOME TO PYTHON BANK")

attempts=3

while attempts>0:
     entered_pin=input("enter your pin:")

     if entered_pin==pin:
          print("login successful")
          break

     else:
          attempts=attempts-1
          print("incorrect pin")
          print("you have",attempts,"attempts")

if attempts==0:
     print("account locked")

else: #gives you choice and methods to use your card
     while True:
          
           print("\n===== ATM MENU =====")
           print("1. Check Balance")
           print("2. Deposit Money")
           print("3. Withdraw Money")
           print("4. Transaction History")
           print("5. Exit")

           choice = input("Enter your choice: ")
       #you should enter your choice of using the atm machine
       
        # 3. Check balance

           if choice == "1":
              print("Your balance is:", balance)

        # 4. Deposit money

           elif choice == "2":
              amount = float(input("Enter deposit amount: "))

              if amount > 0:
                 balance += amount
                 history.append(f"Deposited: {amount}")
                 print("Money deposited successfully!")
              else:
                 print("Invalid amount!")

        # 5. Withdraw money

           elif choice == "3":
              amount = input("Enter withdrawal amount: ")

              if amount <= 0:
                print("Invalid amount!")

              elif amount > balance:
                print("Insufficient balance!")

              else:
                balance -= amount
                history.append(f"Withdrawn: {amount}")
                print("Please collect your money.")

        # 6. Transaction history

           elif choice == "4":
            print("\n===== TRANSACTION HISTORY =====")

            if len(history) == 0:
                print("No transactions yet.")

            else:
                for transaction in history:
                    print(transaction)

        # 7. Exit

           elif choice == "5":
            print("Thank you for using Python Bank!")
            print("Have a nice day!")
            break

           else:
            print("Invalid choice! Try again.")



