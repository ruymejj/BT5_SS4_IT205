i = 1; total = 0; count_big_bill = 0; count_bill = 0;
while 'C':
    customer_bill = int(input(f"Khách hàng {i} - Nhập vào giá trị hóa đơn:"))
    continue_chose = input("Có muốn nhập tiếp không? (c/k): ")
    if (continue_chose.lower() == "k"):
        print("Thoát!");
        break;
    total = total + customer_bill;
    count_bill = i;
    if(customer_bill >= 1000000):
        count_big_bill += 1
    i = i + 1;
print("Báo cáo tổng doanh thu cuối ngày Rikkei Store")
print("Tổng hóa đơn đã xử lí:", count_bill)
print("Tổng doanh thu ngày hôm nay:", total)
print("Số hóa đơn lớn hơn 1 triệu:", count_big_bill)
print(f"Tỉ lệ hóa đơn đạt {(count_big_bill / count_bill) * 100} trên tổng số đơn hàng")