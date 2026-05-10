# Assignment 1

name= 'Kaushal'
city= 'Panadura'
course= 'Python'
level= 'Beginner'

print('='*32)
print(f'{"PROFILE CARD":^32}')
print('='*32)

print(f'{"Name:":<16}{name}')
print(f'{"City:":<16}{city}')
print(f'{"Course:":<16}{course}')
print(f'{"Level:":<16}{level}')

print('='*32)

# Assignment 2

student_id = "S001"
name = "Kaushal"
course = "Python"
status = "Active"

print('ID', student_id, sep=': ', end=' | ' )
print('Name',  name,sep=': ', end=' | ')
print('Course',  course,sep=': ', end=' | ')
print('Status',  status,sep=': ')
print()

# Assignment 3

item1 = "Rice"
qty1 = 2
price1 = 250

item2 = "Tea"
qty2 = 3
price2 = 120

item3 = "Milk Powder"
qty3 = 1
price3 = 1450

print("Assignment 3")
print()

print('='*40)
print(f'{"MINI BILL":^40}')
print('='*40)

print(f'{"ITEM":<16}{"QTY":<8}{"PRICE":<8}{"TOTAL":>8}')
print('='*40)
print(f'{item1:<16}{qty1:<8}{price1:<8}{qty1*price1:>8}')
print(f'{item2:<16}{qty2:<8}{price2:<8}{qty2*price2:>8}')
print(f'{item3:<16}{qty3:<8}{price3:<8}{qty3*price3:>8}')
print('='*40,) 
print(f'{"Grand Total":<31}{500+360+1450:>9}')
print('='*40)
print()

# Assignment 4

print()

name= "Kaushal"
subject1 = "Python"
mark1 = 86

subject2 = "English"
mark2 = 74

subject3 = "ICT"
mark3 = 91

total = mark1+mark2+mark3
average = total/3

if average >= 50:
    result = "PASS"
else:
    result = "FAIL"

print("="*40)
print(f'{"STUDENT MARK SHEET":^40}')
print("="*40)
print("Name:",name)
print()

print(f'{"Subject":<25}{"Marks":>5}')
print("-"*40)
print(f'{subject1:<25}{mark1:>5}')
print(f'{subject2:<25}{mark2:>5}')
print(f'{subject3:<25}{mark3:>5}')
print("-"*40)
print(f'{"Total":<25}{total:>5}')
print(f'{"Average":<25}{average:>5.2f}')
print(f'{"Result":<25}{result:>5}')
print("="*40)

# Assignment 5

customer = "Kaushal"

food1 = "Fride Rice"
qty_1= 2
price_1 = 850
rice_tot = qty_1*price_1

food2 = "Kottu"
qty_2 = 1
price_2 = 700
kottu_tot = qty_2*price_2

food3 = "Coke"
qty_3 = 3
price_3 = 180
coke_tat = qty_3*price_3

service_cha_rate = 0.10
discount_rate = 0.05

total1 = price_1*qty_1
total2 = price_2*qty_2
total3 = price_3*qty_3
subtotal= total1+total2+total3

service_c = subtotal*service_cha_rate
discount = subtotal*discount_rate

gtrand_tot = subtotal+service_c-discount

print()
print("="*50)
print(f'{"RESTAURANT RECEIPT":^50}')
print("="*50)

print("Customer name:",customer)
print()

print(f'{"Food":<20}{"Qty":<10}{"Price":<10}{"Total":>5}')
print("-"*50)

print(f'{food1:<20}{qty_1:<10}{price_1:<10}{rice_tot:>5,}')
print(f'{food2:<20}{qty_2:<10}{price_2:<10}{kottu_tot:>5}')
print(f'{food3:<20}{qty_3:<10}{price_3:<10}{coke_tat:>5}')
print("-"*50)

print(f'{"Subtotal:":<40}{subtotal:>5,}')
print(f'{"Service Charge 10%:":<42}{service_c:>5,.2f}')
print(f'{"Discount 5%:":<42}{discount:>5,.2f}')
print(f'{"Grand Total:":<40}{gtrand_tot:>5,.2f}')
print("="*50)

print(f'{"Thank You, "}{customer}')
      
