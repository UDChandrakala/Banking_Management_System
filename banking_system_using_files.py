print("welcome to apnakatha bank")
tot_amount=0
name=""
amount=0
while True:
    print("1.create account")
    print("2.deposit")
    print("3.withdrawl")
    print("4.balance check")
    #print("5.transaction details")
    #print("6.exit")
    choice=int(input())
    if choice==1:
        name=input("enter the name")
        amount=input("enetr the amount you want to deposit initially")
        with open("register.txt","w") as file:
            file.write(f"{name},{amount}")
            print("name of the cuatomer is: ",name)
            print("amount of the cuatomer deposited intially is: ",amount)
            # file.write("name " + name)
            # file.write("amount " + amount)
        print("registration successful")
    elif choice==2:
        if name == "":
             print("create account first")
             continue
        deposit_amount=int(input("enter anount you want to deposit"))
        with open("register.txt","r") as file:
            data=file.read()
        name,amount=data.split(',')
        if name in data:
                amount=int(amount)
                amount+=deposit_amount
        with open("register.txt","w") as file:
            file.write(f"{name},{amount}")
        print("amount deposited successfully")
    elif choice==3:
        if name == "":
            print("create account first")
            continue
        withdrawl_amount=int(input("enter amount you want to withdrawl"))
        amount=int(amount)
        if withdrawl_amount<=amount:
            amount-=withdrawl_amount
            with open("register.txt","w") as file:
                file.write(f"{name},{amount}")
                print("amount withdrawl successful")
        else:
            print("insufficient balance")
    elif choice==4:
        if name == "":
             print("create account first")
             continue
        with open("register.txt","r") as file:
            #file.write(f"{name},{amount}")
            data=file.read()
            name,amount=data.split(',')
            amount=int(amount)
            print("balance",amount)
            #print(amount)
    else:
        break
    

