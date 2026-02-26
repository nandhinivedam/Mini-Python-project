menu={
    'pizza':200, 'burger':215, 'coke':170, 'coffee':250,'fires':180
}
print('Welcome to our Cafe!')

print('pizza:200 \n burger:215 \n coke:170\n coffee:250\n fires:180')
order_item= input('Enter your item:')


order_total=0

if order_item in menu:
    order_total+=menu[order_item]
order = input('do you want anything else (yes\no):')
if order == 'yes':
    order_item2 = input('enter your second item:')
    if order_item2 in menu:
        order_total+=menu[order_item2]
        print(f'Your order value {order_total}')
    else:
        print(f'your order value:{order_total}')

print('thanks for ordering')



