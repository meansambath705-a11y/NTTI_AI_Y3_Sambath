pd = input('Enter Product: ')
price = float(input ('Enter Price: '))
quantity = int(input('Enter Quantity: '))
dc = float(input('Enter Discount: '))

sub = price * quantity
dc_amount = sub * dc % 100
Grand_Total = sub - dc_amount


print('==================================')
print('          TOTAL INVOICE           ')
print('==================================')
print(f'Product           : {pd}')
print(f'Price             : ${price}')
print(f'Quantity          : {quantity}')
print(f'Discount          : {dc}%')
print(f'Discount Value    : ${dc_amount}')
print('==================================')
