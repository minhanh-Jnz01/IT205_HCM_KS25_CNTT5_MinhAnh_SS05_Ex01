# Vì vòng lặp ngoài duyệt theo tháng, nên dữ liệu được nhập theo từng tháng trước. Báo cáo sẽ nhóm theo tháng, không gom toàn bộ dữ liệu của từng chi nhánh lại với nhau.
# Theo yêu cầu nghiệp vụ, vòng lặp ngoài nên duyệt theo chi nhánh.
# Vòng lặp trong nên duyệt theo tháng.


brand_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

result = ""

for branch in  range(1, month_count +1):
    for month in range(1, brand_count+1):
        revenue = int(input(f"Nhập doanh thu chi nhánh {branch}, tháng {month}: "))
        result = result + f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng\n"
print(result)