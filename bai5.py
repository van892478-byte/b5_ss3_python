# VÒNG LẶP Giữ cho hệ thống Kiosk chạy liên tục cho đến khi người dùng muốn tắt
while True:
    print("      KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI      ")
    print("\n[Nhập thông tin nhân viên]")
    
    # 1. Nhập thông tin chuỗi cơ bản
    employee_id = input("1. Enter Employee ID: ")
    employee_name = input("2. Enter Full Name: ")
    
    # 2. Nhập Lương (Validation: > 0)
    while True:
        current_salary = float(input("3. Enter current Salary in VNĐ (Number > 0): "))
        if current_salary <= 0:
            print("Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!")
        else:
            break
            
    # 3. Nhập Điểm KPI (Validation: 1.0 -> 5.0)
    while True:
        performance_score = float(input("4. Enter Performance Score (1.0 to 5.0): "))
        if performance_score < 1.0 or performance_score > 5.0:
            print("Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0!")
        else:
            break
            
    # 4. Nhập Số năm kinh nghiệm (Validation: >= 0)
    while True:
        experience_years = int(input("5. Enter Year of Experience (Integer >= 0): "))
        if experience_years < 0:
            print("   [!] LỖI: Số năm kinh nghiệm không thể là số âm!")
        else:
            break

    # In Hồ sơ Điện tử
    print("E-PROFILE CẬP NHẬT")
    print("- ID:", employee_id)
    print("- Name:", employee_name)
    print("- Salary:", int(current_salary), "VNĐ") 
    print("- KPI Score:", performance_score, "/ 5.0")
    print("- Experience:", experience_years, "years")
    
    # In Nhật ký hệ thống
    print("IT SYSTEM LOG")
    print("employee_id       |", type(employee_id))
    print("employee_name     |", type(employee_name))
    print("current_salary    |", type(current_salary))
    print("performance_score |", type(performance_score))
    print("experience_years  |", type(experience_years))
    
    lua_chon = input("Do you want to enter another employee? (y/n): ")
    
    # Dùng if-else để kiểm tra xem có muốn thoát không
    if lua_chon == "n" or lua_chon == "N":
        print("\nĐang tắt Kiosk... Tạm biệt!")
        break 