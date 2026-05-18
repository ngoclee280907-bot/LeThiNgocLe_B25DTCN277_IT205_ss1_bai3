print("---------- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ----------")

name_patient = input("Nhập họ tên bệnh nhân: ")
medical_id = input("Nhập mã bệnh án: ")
department = input("Nhập khoa/phòng khám: ")

print("\n---------- PHIẾU KHÁM BỆNH ĐIỆN TỬ ----------")
print(
    "Bệnh nhân:", name_patient,
    "- Mã BA:", medical_id,
    "- Chuyển tới:", department
)

