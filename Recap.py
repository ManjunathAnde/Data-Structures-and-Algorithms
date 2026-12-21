prices=[13,1,5,6,2]
min=prices[0]
profit_holder=0
for i in prices[1:]:
    if i<min:
        min=i
    profit=i-min
    if profit>profit_holder:
        profit_holder=profit
    
print(profit_holder)
