print("Nhập thông tin bệnh nhân")

while True :
    name_petient = input("Nhâp họ tên bệnh nhân: ")
    if name_petient.strip() == "":
        print("Chưa nhập tên!")
    else:
        break
    
from datetime import datetime
while True :
    birthday_year = input("Nhập năm sinh: ")
    birthday_year = int(birthday_year)
    if birthday_year >= 1900 and birthday_year <= datetime.now().year:
        break
    else:
        print("Năm sinh không hợp lệ")
        
while True :
    num_sick = input("Nhập số ngày bệnh: ")
    num_sick = int(num_sick)
    if num_sick < 0:
        print("Số ngày bị bệnh ≥ 0!")
    else:
        break
    
while True :
    degree = input("Nhiệt độ cơ thể (°C): ")
    degree = float(degree)
    if 30 <= degree <= 45:
        break
    else:
        print("Nhiệt độ nằm trong khoảng 30 → 45°C!")
        
while True : 
    price = input("Nhập chi phí khám: ")
    price = int(price)
    if price > 0:
        break
    else:
        print("Chi phí khám > 0!")
        
age_patient = datetime.now().year - birthday_year
sum_price = price * 0.1 + price

def check_sick(degree, num_sick):
    if degree > 38 and num_sick > 3:
        return("Nguy hiểm")
    elif degree > 38:
        return("Sốt cao")
    elif degree > 37.5:
        return("Sốt nhẹ")
    else:
        return("Bình thường")
        
def eval(check_sick, age_patient):
    if check_sick == "Nguy hiểm":
        if age_patient > 60:
            return("Cấp cứu")
        else:
            return("Ưu tiên cao")
    else:
        return("Bình thường")
        
def avl_price(sum_price):
    if sum_price > 500000:
        return("Cao")
    else:
        return("Thấp")

print(" --- Kết quả --- ")
print(f"Họ tên bệnh nhân: {name_petient}")
print(f"Tuổi: {age_patient}")
print(f"Nhiệt độ cơ thể (°C): {degree}")
print(f"Chi phí khám: {price}")
print("")
print(f"Tình trạng: {check_sick(degree, num_sick)}")
print(f"Mức độ ưu tiên: {eval(check_sick, age_patient)}")
print("")
print(f"Tổng chi phí: {sum_price}")
print(f"Mức chi phí: {avl_price(sum_price)}")