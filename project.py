# Câu 1
price = int(input("Nhập đơn giá của sản phẩm: "))
quantity = int(input("Nhập số lượng mua: "))
sum = price * quantity
if(sum > 1000000):
    print(f"Số tiền cuối cùng khách phải thanh toán : {sum - (sum//10)}VND")
else:
    print(f"Số tiền cuối cùng khách phải thanh toán : {sum}VND")

# câu 2
passwword = "123456"
check = 0
while True:
    check +=1
    count= input("Nhập mật khẩu ")
    if(count == passwword):
        print("Đăng nhập thành công!")
        break
    else:
        if(check == 3):
            print("Tài khoản đã bị khóa!")
            break
        print("mật khẩu sai, vui lòng nhập lại!")
    

# câu 3
total_boxes = 0
total_goods = 0
total = 0
while True:
    total +=1
    check = int(input(f"Nhập số lượng lượng sản phẩm của thùng {total}: "))
    if(check < 0):
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
    elif(check == 0):
        break
    else:
        total_boxes +=1
        total_goods +=check
print(f"Tổng số thùng hàng hợp lệ đã đếm: {total_boxes} thùng")
print(f"Tổng số lượng sản phẩm thu được: {total_goods} sản phẩm")
