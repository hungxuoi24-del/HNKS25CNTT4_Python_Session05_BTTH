while True:
    # nhập số lượng nhân viên nếu nhỏ hơn 0 thì nhập lại 
    quanity_employee = int(input("\nNhập số lượng nhân viên: "))
    if quanity_employee > 0:
        break
    else: 
        print("Số lượng nhân viên không hợp lệ!")

# duyêt qua và xử lý từng nhân viên
for i in range(1, quanity_employee + 1):
    print(f"\nNhập thông tin nhân viên thứ {i}")
    input_name = input("Nhập tên nhân viên: ")
    input_workday = int(input("Nhập số ngày làm: "))

    # Kiểm tra số ngày đi làm
    if input_workday < 0 or input_workday > 22:
        print("Dữ liệu không hợp lệ!")
        continue
        
    if input_workday == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        continue

    # in ra số ngày làm bằng số "*"   
    print(f"{input_name}: ", end = "")
    for j in range(1, input_workday + 1):
        print(f"*", end = "")
    print()
    
    # kiểm tra và in ra mức độ làm việc
    if input_workday >= 18:
        print("Làm việc chăm chỉ")
    elif input_workday < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")