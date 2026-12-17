actual_cost = float(input(" Please Enter the Actual Product Price: "))
sale_cost = float(input(" Please Enter the Sales Cost : "))

if (sale_cost>actual_cost):
    profit= sale_cost-actual_cost
    print( "Total Profit = ", profit)
else:
    loss= actual_cost-sale_cost
    print("Total loss= ", loss)