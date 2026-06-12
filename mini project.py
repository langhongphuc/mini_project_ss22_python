devices = [
    {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
    {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
]

# Hàm tìm id
def find_devices(devices_list, id):
    for device in devices_list:
        if device['id'] == id:
            return device
    return None

# Hàm của case 1
def show_devices(devices_list):
    if devices_list == []:
        print('Hệ thống hiện chưa có thiết bị giám sát nào!')
        return
    
    print('--- DANH SÁCH THIẾT BỊ GIÁM SÁT ---')
    print(f'{'MÃ TB':<8} | {'VỊ TRÍ PHÂN XƯỞNG':<20} | {'CHỈ SỐ CŨ':<10} | {'CHỈ SỐ MỚI':<10} | {'TRẠNG THÁI'}')

    for device in devices_list:
        print(f'{device['id']:<8} | {device['location']:<20} | {device['old_index']:<10} | {device['new_index']:<10} | {device['status']}')


# Hàm của case 2
def update_indices(devices_list):
    print('--- CẬP NHẬT CHỈ SỐ ĐIỆN ---')

    while True:
        id = input('Nhập mã thiết bị: ').strip().upper()

        if id == '':
            print('Mã thiết bị không được để trống !!!')
            continue

        device = find_devices(devices_list, id)

        if device is None:
            print('[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống')
            continue
        break

    while True:
        old_index = input('Nhập chỉ số cũ: ').strip()

        if old_index == '':
            print('Chỉ số cũ không được để trống !!!')
            continue
        
        try:
            old_index = int(old_index)

            if old_index < 0:
                print('Chỉ số cũ phải lớn hơn hoặc bằng 0')
                continue
            break
            
        except ValueError:
            print('Chỉ số cũ phải là số')


    while True:
        new_index = input('Nhập chỉ số mới: ').strip()

        if new_index == '':
            print('Chỉ số mới không được để trống !!!')
            continue
        
        try:
            new_index = int(new_index)

            if new_index < 0:
                print('Chỉ số mới phải lớn hơn hoặc bằng 0')
                continue
            break
            
        except ValueError:
            print('Chỉ số mới phải là số')

    device['old_index'] = old_index
    device['new_index'] = new_index

    print('Cập nhật chỉ số thành công')
    

# Hàm của case 3
def trigger_overload_alert(devices_list):
    print('--- KÍCH HOẠT TRẠNG THÁI CẢNH BÁO ---')

    while True:
        id = input('Nhập mã thiết bị cần duyệt: ').strip().upper()

        if id == '':
            print('Mã thiết bị không được để trống')
            continue

        device = find_devices(devices_list, id)

        if device is None:
            print('Không tìm thấy thiết bị')
            continue
        break

    consumption = (device['new_index'] - device['old_index'])

    if consumption > 50000:
        if device['status'] == 'Normal':
            device['status'] == 'Overload'
            print(f'[Thành công]: Thiết bị {id} đã được kích hoạt trạng thái OVERLOAD!')

        else:
            print(f'[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!')

    else:
        print('Thiết bị chưa vượt ngưỡng cảnh báo')


# Hàm tính toán của case 4
def calculate_energy_financials(devices_list):
    if devices_list == []:
        return 0.0, 0.0, 0.0
    
    tong_kwh_tieu_thu = 0

    for device in devices_list:
        consumption = (device['new_index'] - device['old_index'])
        tong_kwh_tieu_thu += consumption

    if tong_kwh_tieu_thu >= 50000:
        phan_tram_chiet_khau = 3
    else:
        phan_tram_chiet_khau = 0

    tong_tien_sau_chiet_khau = (tong_kwh_tieu_thu * 3000) * (100 - phan_tram_chiet_khau) / 100

    return(tong_kwh_tieu_thu, phan_tram_chiet_khau, tong_tien_sau_chiet_khau)


# Hàm hiển thị của case 4
def show_energy_financials(devices_list):
    tong_kwh_tieu_thu, phan_tram_chiet_khau, tong_tien_sau_chiet_khau = calculate_energy_financials(devices_list)

    print('--- BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG ---')
    print(f'+ Tổng tiền điện tiêu thụ thực tế: {tong_kwh_tieu_thu:,} kWh')
    print(f'Tỷ lệ chiết khấu áp dụng từ nhà nước: {phan_tram_chiet_khau}%')
    print(f'Tổng chi phí năng lượng phải trả sau khi chiết khấu: {tong_tien_sau_chiet_khau:,} VND')


def main():
    while True:
        print('''
=====================================================
SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN
              
=====================================================
1. Xem danh sách thiêt bị giám sát
2. Cập nhật chỉ sô điện tiêu thụ (Check-in)
3. Kích hoạt trạng thái cảnh báo quá tải
4. Tính tổng lượng điện & Chi phí năng lượng
5. Thoát chương trinh
=====================================================''')
        
        choice = input('Mời chọn chức năng (1-5): ').strip()

        match choice:
            case '1':
                show_devices(devices)
            case '2':
                update_indices(devices)
            case '3':
                trigger_overload_alert(devices)
            case '4':
                show_energy_financials(devices)
            case '5':
                print('Cảm ơn bạn đã sử dụng phân mem Smart Energy Monitor!')
                print('[Chương trình kêt thúc]')
            case _:
                print('Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 5')
                break
main()