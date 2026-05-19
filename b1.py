print('--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---')

total_budget = 0
for employee_number in range (1,4):
    salary = int(input('Nhập mức lương(VNĐ): '))
    total_budget = total_budget + salary
    
print('=> Kết quả: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ : ',total_budget, 'VND')


#  Vì total_budget = 0 ở trong vòng lặp nên sau mỗi lần lặp sẽ bị reset số tiền

