# Nuyên nhân: do đặt vòng lặp month ở ngoài và vòng lặp branch ở trong, hệ thống bị chạy sai thứ tự
# vòng lặp ngoài đổi thành branch và vòng lặp trong đổi thành month


# sửa chữa lại code:
branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3
result = "" 

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(input(f"Nhập doanh thu chi nhánh {branch}, tháng {month}: "))
        result += f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng\n"
print("-----------Kết quả----------: ")
print(result)