# Weekly expenses for different categories
# [Food, Transport, Utilities]
monthly_expenses = [
   [200, 50, 100],  # Week 1
   [180, 60, 110],  # Week 2
   [220, 55, 105],  # Week 3
   [210, 65, 95]    # Week 4
]
# Calculates expenses
# Use loop statements
total_expenses_category = [0,0,0]
total_expenses_week = [0,0,0,0]
total_expenses_month = 0
for x in range(len(monthly_expenses)):
    for y in range(len(monthly_expenses[x])):
        amount = monthly_expenses[x][y]
        total_expenses_category[y]+= amount
        total_expenses_week[x] += amount
        total_expenses_month += amount


print('MONTHLY EXPENSES')
print('----------------')
print('Food:',total_expenses_category[0])
print('Transport:', total_expenses_category[1])
print('Utilities:', total_expenses_category[2])
print('Week 1:',total_expenses_week[0])
print('Week 2:',...)
print('Week 3:',...)
print('Week 4:',...)
print('---------------')
print('TOTAL:',total_expenses_month)