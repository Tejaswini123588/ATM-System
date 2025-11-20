# operation
operations=(
    "1.Balance enquiry\n"
    "2.Withdrawal\n"
    "3.deposit\n"
    "4.transfer\n"
    "5.mini statement\n"
    "6.logout\n"
)
# Accounts Table
account_table= {
    12345:"abcd",
    12346:"abce"
}
users_table={
    12345:["sweety",'sweety@gmail.com',1000],
    12346:["megha",'megha@gmail.com',500]
}
# login function
def login(account:int,password:str):
    # check whether account number is present in accounts table or not
    if account in account_table:
       if password== account_table[account]:
          print("User successfully login to codegnan ATM")
          return True
       else:
          print("Please check your login credentials")
    else:
       print("User not found")
    return False

# operations implementation
# balance function definition
def balance(account:int):
    if account in users_table:
       amount=users_table[account][2]
       return f"Current balance is {amount}"
    else:
       return "User not found"


# Withdrawal function definition
def withdrawal(account:int,amount:int):
    if account in users_table:
       curr_amount=users_table[account][2]
       if curr_amount>=amount:
          users_table[account][2]-=amount
          return f"Withdrawal successful and Current balance is {users_table[account][2]}"
       else:
            return "Insufficient amount"
    else:
         return "User not found"



# Deposit function definition
def deposit(account:int,amount:int):
    if account in users_table:
       users_table[account][2]+=amount
       return f"{amount} Deposit successful and current balance is {users_table[account][2]} "
    else:
       return "User not found"


#Transfer function definition
def transfer(account:int,to_account:int,amount:int):
    if account in users_table:
       if to_account in users_table:
         curr_amount=users_table[account][2]
         if curr_amount>=amount:
            users_table[account][2]-=amount
            users_table[to_account][2]+=amount
            return f"{amount} transfer successful and Current balance is {users_table[account][2]}"
         else:
             return "Insufficient amount"
       else:
             return "Receiver User not found"
    else:
        return "User not found"


# Mini statement function definition
def ministatement(account:int):
    return "Development under Processing...."

# Logout function definition
def logout():
    print("User successfully logout")
    exit()

    # Main Function
if __name__== "__main__":
  print("Welcome to codegnan ATM")
  account_no=int(input("please enter your account number:"))
  password=input("please enter your password:")
  login_val=login(account=account_no,password=password)
  while login_val:
       print(*operations)
       choice=int(input("Please select your operation:"))

       if choice==1:
          # call balance function
          print(balance(account=account_no))

       elif choice==2:
          # call withdrawal function
          withdrawal_amount=int(input("please enter your withdraw amount"))
          print(withdrawal(account=account_no,amount=withdrawal_amount))

       elif choice==3:
          deposit_amount=int(input("please enter your deposit amount"))
          #call deposit function
          print(deposit(account=account_no,amount=deposit_amount))


       elif choice==4:
          # call transfer function
          receiver_acc=int(input("please enter receiver account number:"))
          transfer_amount=int(input("please enter your transfer amount"))
          print(transfer(account=account_no, to_account=receiver_acc,amount=transfer_amount))

       elif choice==5:
          #call ministatement function
           print(ministatement(account=account_no))

       elif choice==6:
          # call logout function
          logout()
        
       else:
          print("please select valid operation")
          

