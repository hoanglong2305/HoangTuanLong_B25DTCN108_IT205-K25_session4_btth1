# Chức năng 1
order_price = float(input('VUi lòng nhập số tiền ban đẩu của hóa đơn: '))

# chức năng 2
if order_price >= 500000:
    price_discount = float(order_price * 0.1)
else:
    price_discount = 0

# chức năng 3
afford_price = order_price - price_discount
    
print(' --- HÓA ĐƠN THANH TOÁN RIKKEI STORE --- ')
print(f'số tiền giảm giá: {price_discount}')
print(f'số tiền phải trả: {afford_price}')