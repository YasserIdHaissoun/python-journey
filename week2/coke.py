amount_due = 50
while amount_due > 0:
    print("Amount Due:", amount_due) 

    coin = input("Insert Coin: ")
    
    coin = int(coin)

    if coin == 25:
        amount_due = amount_due - coin

    elif coin == 10:
        amount_due = amount_due - coin
        
    elif coin == 5:
        amount_due = amount_due - coin

change = amount_due * -1
print("change Owed:", change)