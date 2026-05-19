current_year = 2026
patient_name = input("Nhập tên bệnh nhân: ")
birth_year = int(input("Nhập năm sinh: "))
sick_days = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
medical_cost = float(input("Nhập chi phí khám: "))

if birth_year < 1900 or birth_year > current_year or sick_days < 0 or temperature < 30 or temperature > 45 or medical_cost <= 0:
    print("LỖI: Dữ liệu không hợp lệ!")
else:
    age = current_year - birth_year
    extra_fee = medical_cost * 0.1
    total_cost = medical_cost + extra_fee
    if temperature > 38 and sick_days > 3:
        health_status = "Nguy hiểm"
    elif temperature > 38:
        health_status = "Sốt cao"
    elif temperature > 37.5:
        health_status = "Sốt nhẹ"
    else:
        health_status = "Bình thường"
    if health_status == "Nguy hiểm":
        if age > 60:
            priority = "Cấp cứu"
        else:
            priority = "Ưu tiên cao"
    else:
        priority = "Bình thường"

    cost_level = "Cao" if total_cost > 500000 else "Thấp"

    print("\n--- KẾT QUẢ ---")
    print("Tên:", patient_name)
    print("Tuổi:", age)
    print("Nhiệt độ:", temperature, "°C")
    print("Số ngày bệnh:", sick_days)

    print("\nTình trạng:", health_status)
    print("Mức độ ưu tiên:", priority)

    print("\nTổng chi phí:", total_cost, "VND")
    print("Mức chi phí:", cost_level)