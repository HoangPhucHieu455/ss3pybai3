full_name =input("Nhập vào họ và tên bệnh nhân  :")
age =int(input( "Nhập vào tuổi của bệnh nhân : "))

if age <0 or age > 150:
    print("Tuổi không hợp lệ : ")
if full_name.strip() =="":
    print("Tên không được để trống hoặc nhập dấu cách ")

if age < 6:
    print ("ƯU TIÊN :Bệnh nhi - Chuyển thẳng phòng khám Nhi " )
elif age >80 :
    print("ƯU TIÊN :Người cao tuổi - Hỗ trợ xe lăn ,chuyển dến phòng khám Lão khoa ")
else :
    print("KHÁM THƯỜNG : Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh ")