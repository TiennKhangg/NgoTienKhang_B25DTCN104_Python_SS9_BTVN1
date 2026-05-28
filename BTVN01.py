delivery_orders = ["GE001", "GE002", "GE003"]
delivery_orders.append(input("Nhập đơn hàng mới: "))
delivery_orders.insert(0,input("Nhập đơn hàng ưu tiên: "))
delivery_orders.pop(input("Nhập vị trí index muốn xóa: "))
last_orders = delivery_orders.pop()

print(f"Danh sách đơn hàng còn lại : {delivery_orders}")
print(f"Đơn hàng được bàn giao : {last_orders}")

#sau khi chạy câu lệnh delivery_orders.insert(0, "GE000") thì chương trình sẽ thêm đơn hàng mới ở vị trí đầu tiên
# Sau khi chèn "GE000" vào đầu danh sách, "GE002" đang nằm ở index 2
# delivery_orders.remove(3) lỗi vì remove xóa theo giá trị k phải Index 
# remove xóa theo giá trị
# pop xóa theo vị trí
# Vì biến transferred_order chưa được tạo hoặc tên biến bị sai so với lúc gán giá trị
# muốn lưu lại đơn hàng lấy ra bằng pop() viết lệnh :
# abc = cde.pop(index)