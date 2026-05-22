# Câu 1:
price = int(input("Nhập đơn giá của sản phẩm: "))
quantity = int(input("Nhập số lượng sản phẩm: "))

total_amount = price * quantity

if total_amount >= 1000000:
    final_costs = total_amount * 0.9
else:
    final_costs = total_amount
    
print(f"Tổng số tiền khách phải thanh toán là: {final_costs}")

# Câu 2:
correct_password = "123456"
max_attempts = 3
attempts = 0

while attempts < max_attempts:
    password = input("Mời nhập maatj khẩu: ")
    if password == correct_password:
        print("Đăng nhập thành công !")
        exit()
    else:
        attempts += 1
        if attempts >= max_attempts:
            print("Tài khoản đã bị khóa !")
            exit()
        print("Mật khẩu sai vui lòng nhập lại !")

# Câu 3:
total_products = 0
legit_boxes = 0

while True:
    quantity = int(input("Nhập số lượng sản phẩm của thùng: "))
    if quantity == 0:
        break
    elif quantity == 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này !")
        continue


