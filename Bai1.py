branch_count = int( input("Nhập sỗ lượng chi nhanh: "))
month_count = 3

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(input(f"Nhập doanh thu Chi nhánh {branch}, thang {month}: "))

    print(
        f"Chi nhanh {branch}, thang {month}: "
        f"{revenue} trieu đông"
    )