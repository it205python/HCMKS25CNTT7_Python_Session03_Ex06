while True:
    length_number = int(input('Nhập số lượng nhân viên: '))
    print()

    for i in range(1, length_number + 1):
        print(f'Nhân viên {i}')
        employee_name = input('Nhập tên nhân viên: ')
        work_days = int(input('Nhập số ngày đi làm: '))

        print('Thông tin nhân viên')
        print(f'Tên: {employee_name}')
        print(f'Số ngày đi làm: {work_days}')

        if (work_days < 20):
            print('Cần cải thiện chuyên cần')
        else:
            print('Nhân viên chuyên cần tốt')
        
        print('')

    is_check = input('Tiếp tục chương trình? (y/n): ')

    if(is_check == 'n'):
        break

print('Chương trình kết thúc')
