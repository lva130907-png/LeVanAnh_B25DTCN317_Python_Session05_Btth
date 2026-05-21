quantity = int(input("Nhập số lượng nhân viên: "))
if quantity < 0 :
    print("Số lượng không hợp lệ")
else:
    for i in range(1, quantity + 1):
        full_name = input("\nNhập tên nhân viên: ")
        number_of_day = int(input("Nhập số ngày làm ( trong khoảng 0-22 ): "))
        if number_of_day < 0 or number_of_day > 22:
            print("Dữ liệu không hợp lệ")
            continue

        if number_of_day == 0:
            print("Nhân viên nghỉ toàn bộ tháng")
            continue

        print(f"{full_name}: ", end="")
        for i in range(1):
            for j in range(number_of_day):
                print("*", end="")
        
        if number_of_day >= 18:
            print("\nLàm việc chăm chỉ")
        elif number_of_day < 10:
            print("\nLàm việc ít")
        else:
            print("\nLàm việc bình thường")
