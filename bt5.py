patient_name = input("Nhập họ và tên bệnh nhân (Patient Name): ")
age = int(input("Nhập tuổi bệnh nhân (Age): "))
spo2 = float(input("Nhập nồng độ oxy trong máu (SpO2 - %): "))
heart_rate = int(input("Nhập nhịp tim (Heart Rate - bpm): "))
result = ""
    # Ép kiểu chữ thường và xóa khoảng trắng thừa để tránh lỗi nhập liệu
has_health_insurance = input("Có thẻ Bảo hiểm Y tế không? (yes/no): ").strip().lower()

if(has_health_insurance != 'yes' and has_health_insurance != 'no'):
    print('Nhập lại đi');

if(spo2 < 90 or heart_rate >120):
     result = "Báo động đỏ.";
elif((spo2 >=90 and spo2 <= 95) or (heart_rate >= 100 and heart_rate <= 120 )):
    result = "Báo động vàng (Chú ý)";
else:
    result = "Khám thường";
    fee_result = ""
if(age <=6 or age >=80):
     fee_result = "Free";
elif(has_health_insurance == 'yes'):
    fee_result = "Giảm 50%";
else:
     fee_result = "Thu 100%";

     
print('======Phiếu khám bệnh===========');
print('Họ và tên:',patient_name);
print('Tuổi:',age);
print('Nồng độ oxy trong máu:',spo2);
print('Nhịp tim:',heart_rate);
print('Có thẻ bảo hiểm y tế k:',has_health_insurance);
print('Mức độ:',result);
print('Viện phí:',fee_result);