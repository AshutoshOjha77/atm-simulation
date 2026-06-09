tasks=[]
while True:
    print("Welcome to my ATM Simulator")
    print("1. Deposit money" )
    print("2. check balance" )
    print("3. Withdraw the money" )
    print("4. Exit" )
    n = int(input("Choose your choice :- " ))

    if n == 1:
            a= int(input("Enter the amount you wanna deposit " ))
            tasks.append(a)
            print("Amount Sucessfully Added")
        
    elif n == 2:
            if len(tasks)== 0:
                print(" ZERO bank balance ") 
            else :
                 print(f"Your balance is Rs.{sum(tasks)}")
                
    elif n == 3:
         if len(tasks)== 0:
            print(" ZERO bank balance") 
         else :
         
            print(f"The total moeny in bank is Rs.{sum(tasks)}")
               
            b = int(input("How much amount you want to withdraw "))
            balance = sum(tasks) - b
            tasks.append(-b)
            print("Remaining Money is Rs.", sum(tasks))

    elif n == 4:
         print("Thank you for choosing this Bank ")
         break
    else:
         print("Invalid number, try again")     

