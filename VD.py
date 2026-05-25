print("--- PRE-OPERATIVE SCREENING SYSTEM ---")
try:
    age = int(input("Enter patient's age: "))
    bps = int(input("Enter Systolic Blood Pressure (mmHg): "))
    blood_sugar = int(input("Enter Blood Sugar (mg/dL): "))
except ValueError:
    print("Dữ liệu nhập vào không hợp lệ (Phải là số nguyên)!")
    exit()

if age < 0 or bps < 0 or blood_sugar < 0:
    print("LỖI: Dữ liệu nhập vào không hợp lệ (Các chỉ số không thể âm)!")
    exit()

if age < 75:
    if 90 <= bps <= 140:
        if blood_sugar < 150:
            # Vượt qua tất cả các vòng kiểm tra
            print("\nKẾT LUẬN: ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
        else:
            print("\nKẾT LUẬN: TỪ CHỐI PHẪU THUẬT")
            print("Lý do: Đường huyết quá cao ({} mg/dL >= 150 mg/dL)".format(blood_sugar))
    else:
        print("\nKẾT LUẬN: TỪ CHỐI PHẪU THUẬT")
        print("Lý do: Huyết áp tâm thu nằm ngoài ngưỡng an toàn 90-140 mmHg (Hiện tại: {} mmHg)".format(bps))
else:
    print("\nKẾT LUẬN: TỪ CHỐI PHẪU THUẬT")
    print("Lý do: Tuổi bệnh nhân quá cao ({} tuổi >= 75 tuổi)".format(age))