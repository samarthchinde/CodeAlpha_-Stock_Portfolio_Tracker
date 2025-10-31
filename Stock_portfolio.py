stock={'AAPL': 180,
       'TSLA': 250,
       'GOOGL':130,
       'AMZN':145,
       'MSFT':310 }
port={}
print("")
print("--------------------------------------")
print("Welcome to the Stock Portfolio Tracker")
print("--------------------------------------")
while True:
    print("")
    print("1.List Of Stocks\n2.Add Stock To Portfolio\n3.Remove Stock\n4.Show Portfolio\n5.Exit")
    print("")
    choice=int(input("Enter your choice: "))
    if choice==1:
        print()
        print("\t   STOCKS")
        for i in stock:
            print("\t"+str(i)+"\t"+"$"+str(stock[i]))
    elif choice==2:
        print()
        inp=input("Enter Stock Name: ").strip().upper()
        if inp in stock:
            qty=int(input("Enter Quantity: "))
            port[inp]=[qty,stock[inp]]
            print(port)
            print("Portfolio Updated Successfully")
        else:
            print("Stock Not Found")
    elif choice==3:
        print()
        inp=input("Enter Stock Name: ").strip().upper()
        if inp in port:
            port.pop(inp)
        else:
            print("Stock Not Found")
    elif choice==4:
        print()
        print("--------Portfolio--------")
        print()
        print("STOCK\tQTY  PRICE \tTOTAL")
        print("__________________________")
        for i in port:
            print(str(i)+"\t"+str(port[i][0])+" "+" * "+""+str(port[i][1])+"\t"+"="+str(port[i][0]*port[i][1]))
    elif choice==5:
        break
print("Thank you for using Stock Portfolio Tracker")



