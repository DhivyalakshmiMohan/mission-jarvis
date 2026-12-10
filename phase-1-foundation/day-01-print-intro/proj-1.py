#EXPENSE TRACKER (project 1)

budget = 3000
expenses = ["coffee:120", "bus:40", "lunch:250", "book:399"]

print("Budget:", budget)
print("Items:", len(expenses))

list1=expenses[0].split(":")
list2=expenses[1].split(":")
list3=expenses[2].split(":")
list4=expenses[3].split(":")

print(list1[0], ":", int(list1[1]))
print(list2[0], ":", int(list2[1]))
print(list3[0], ":", int(list3[1]))
print(list4[0], ":", int(list4[1]))
total_spent = int(list1[1]) + int(list2[1]) + int(list3[1]) + int(list4[1])
print ("total spent:" , total_spent)
print("remaining :" , budget - total_spent)
print("% of budget :",round((total_spent/budget)*100,2),"%")