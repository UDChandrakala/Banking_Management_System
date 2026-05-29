#also add transaction history as option 4
print("welcome to apnakatha bank")
transaction=[]
tot_amount=0
while True:
    print("\n1.deposit")
    print("2.withdrawl")
    print("3.balance check")
    print("4.transaction details")
    print("5.exit")
    n=int(input())

    match n:
        case 1:
            print("how much amount would you like to deposit")
            amount=int(input())
            if amount>0:
                tot_amount=tot_amount+amount
                transaction.append(("deposit ",amount))
                print("tot_amount is successfully deposited ",tot_amount)
            else:
                 print("deposit valid amount ")
        case 2:
            print("how much amount would you like to withdrawl")
            amount=int(input())
            if amount<=tot_amount:
                tot_amount=tot_amount-amount
                transaction.append(("withdrawl ",amount))
                print("amount withdrawl is successful ")
                #print("available balance is",tot_amount)
            else:
                print("appki bank me insufficient amount hai")
        case 3:
            print("available balance in your account is",tot_amount)
        case 4:
            for name,amt in enumerate(transaction):
                print(name,amt)
        case 5:
            print("thank you for visiting")
            break
        case _:
            exit()
        