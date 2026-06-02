GIA_XE_MAY = 5000
GIA_O_TO = 20000

bai_xe = []
next_id = 1

while True:
    choice_input = input('''======================================
    QUẢN LÝ BÃI XE - SMART PARKING    
======================================
1. Check-in (Đăng ký xe vào)
2. Báo cáo tồn kho (Hiển thị danh sách)
3. Tìm kiếm xe (Theo biển số)
4. Check-out (Xử lý xe ra & Tính phí)
5. Thoát chương trình
======================================
Nhập lựa chọn của bạn (1-5): ''').strip()

    if choice_input.isdigit():
        choice = int(choice_input) 
    else:
        print("[Lỗi]: Vui lòng nhập một số nguyên từ 1 đến 5!")
        continue

    match choice:
        case 1:
            print("\n--- [CHECK-IN: ĐĂNG KÝ XE VÀO] ---")
            while True:
                bien_so = input("Nhập biển số xe: ").strip().upper() 
                if not bien_so:
                    print("[Lỗi]: Biển số xe không được để trống!")
                    continue
                trung_bien_so = any(xe["plate"] == bien_so for xe in bai_xe)
                if trung_bien_so:
                    print(f"[Lỗi / ERR-01]: Biển số {bien_so} đang có trong bãi, không thể check-in tiếp!")
                else:
                    break

            while True:
                loai_xe_input = input("Nhập loại xe (1: Xe máy | 2: Ô tô): ").strip()
                if loai_xe_input.isdigit() and int(loai_xe_input) in [1, 2]:
                    loai_xe = int(loai_xe_input)
                    break
                print("[Lỗi]: Loại xe phải là số nguyên 1 (Xe máy) hoặc 2 (Ô tô)!")

            while True:
                gio_vao_input = input("Nhập giờ vào (0-24): ").strip()
                if gio_vao_input.isdigit() and 0 <= int(gio_vao_input) <= 24:
                    gio_vao = int(gio_vao_input)
                    break
                print("[Lỗi]: Giờ vào hợp lệ phải là số nguyên từ 0 đến 24!")

            xe_moi = {
                "id": next_id,
                "plate": bien_so,
                "type": loai_xe,
                "entry_time": gio_vao,
            }
            bai_xe.append(xe_moi)
            print(f"[Thành công]: Đã đăng ký xe vào bãi với ID: {next_id}")
            next_id += 1

        case 2:
            print("\n--- [BÁO CÁO TỒN KHO] ---")
            if not bai_xe:
                print("[Thông báo: Bãi xe hiện đang trống!]")
            else:
                print(f"{'ID':<5} | {'Biển số xe':<15} | {'Loại xe':<10} | {'Giờ vào':<8}")
                print("-" * 48)
                for xe in bai_xe:
                    ten_loai_xe = "Xe máy" if xe["type"] == 1 else "Ô tô"
                    print(f"{xe['id']:<5} | {xe['plate']:<15} | {ten_loai_xe:<10} | {xe['entry_time']:<8}h")

        case 3:
            print("\n--- [TÌM KIẾM XE] ---")
            tim_bien_so = input("Nhập biển số xe cần tìm: ").strip().upper()
            if not tim_bien_so:
                print("[Lỗi]: Từ khóa tìm kiếm không được để trống!")
                continue
            xe_tim_thay = next((xe for xe in bai_xe if xe["plate"] == tim_bien_so), None)
            if xe_tim_thay:
                ten_loai_xe = "Xe máy" if xe_tim_thay["type"] == 1 else "Ô tô"
                print(f"-> Tìm thấy xe ID {xe_tim_thay['id']}: Loại xe: {ten_loai_xe} | Giờ vào: {xe_tim_thay['entry_time']}h")
            else:
                print(f"[Lỗi / ERR-04]: Không tìm thấy biển số {tim_bien_so} trong hệ thống!")

        case 4:
            print("\n--- [CHECK-OUT: XỬ LÝ XE RA & TÍNH PHÍ] ---")
            out_bien_so = input("Nhập biển số xe cần ra: ").strip().upper()
            if not out_bien_so:
                print("[Lỗi]: Biển số xe không được để trống!")
                continue
            xe_out = next((xe for xe in bai_xe if xe["plate"] == out_bien_so), None)
            if not xe_out:
                print(f"[Lỗi / ERR-04]: Không tìm thấy biển số {out_bien_so} trong hệ thống!")
                continue

            while True:
                gio_ra_input = input("Nhập giờ ra: ").strip()
                if gio_ra_input.isdigit() and int(gio_ra_input) >= xe_out["entry_time"] and int(gio_ra_input) <= 24:
                    gio_ra = int(gio_ra_input)
                    break
                print(f"[Lỗi]: Giờ ra phải từ {xe_out['entry_time']}h đến 24h!")

            thoi_gian_gui = gio_ra - xe_out["entry_time"]
            
            if thoi_gian_gui == 0:
                thoi_gian_gui = 1
                
            don_gia = GIA_XE_MAY if xe_out["type"] == 1 else GIA_O_TO
            tong_phi = thoi_gian_gui * don_gia

            print(f"Thời gian gửi: {thoi_gian_gui} giờ")
            print(f"Tổng phí phải trả: {tong_phi:,} VND")
            
            bai_xe.remove(xe_out)
            print(f"[Thành công]: Đã xóa xe ID {xe_out['id']} ra khỏi hệ thống!")

        case 5:
            print("\n[Hệ thống]: Đang thoát chương trình. Tạm biệt!")
            break

        case _:
            print("[Lỗi]: Lựa chọn không hợp lệ! Vui lòng chọn trong khoảng từ 1-5.")
