don_hang_hien_tai = {
    "ten_nguoi_gui": "",
    "sdt_nguoi_gui": "",
    "dia_chi_lay": "",
    "ten_nguoi_nhan": "",
    "sdt_nguoi_nhan": "",
    "dia_chi_giao": "",
    "note": ""
}

while True:
    print("\n" + "=" * 50)
    print("GRAB EXPRESS")
    print("=" * 50)
    print("1. Nhap du lieu don hang va xem bao cao thong ke")
    print("2. Chuan hoa ma don hang")
    print("3. An so dien thoai khach hang")
    print("4. Tim kiem va thay the tu khoa trong ghi chu")
    print("5. Thoat chuong trinh")
    print("=" * 50)

    try:
        lua_chon = int(input("Moi ban nhap lua chon (1-5): "))
        
        if lua_chon < 1 or lua_chon > 5:
            print("Lua chon khong hop le! Vui long nhap so tu 1 den 5.")
            continue
    except ValueError:
        print("Lua chon khong hop le! Vui long nhap mot so nguyen.")
        continue

    if lua_chon == 1:
        print("\n--- CHUC NANG 1: NHAP DU LIEU DON HANG VA BAO CAO ---")
        
        ten_nguoi_gui = input("Nhap ten nguoi gui: ")
        if not ten_nguoi_gui or ten_nguoi_gui.strip() == "":
            print("Ten nguoi gui khong duoc bo trong.")
            continue
        
        sdt_nguoi_gui = input("Nhap SDT nguoi gui: ")
        if not sdt_nguoi_gui or sdt_nguoi_gui.strip() == "":
            print("SDT nguoi gui khong duoc bo trong.")
            continue
        
        dia_chi_lay = input("Nhap dia chi lay hang: ")
        
        ten_nguoi_nhan = input("Nhap ten nguoi nhan: ")
        if not ten_nguoi_nhan or ten_nguoi_nhan.strip() == "":
            print("Ten nguoi nhan khong duoc bo trong.")
            continue
        
        sdt_nguoi_nhan = input("Nhap SDT nguoi nhan: ")
        if not sdt_nguoi_nhan or sdt_nguoi_nhan.strip() == "":
            print("SDT nguoi nhan khong duoc bo trong.")
            continue
        
        dia_chi_giao = input("Nhap dia chi giao hang: ")
        
        note = input("Nhap ghi chu giao hang: ")
        
        don_hang_hien_tai["ten_nguoi_gui"] = ten_nguoi_gui.strip()
        don_hang_hien_tai["sdt_nguoi_gui"] = sdt_nguoi_gui.strip()
        don_hang_hien_tai["dia_chi_lay"] = dia_chi_lay.strip()
        don_hang_hien_tai["ten_nguoi_nhan"] = ten_nguoi_nhan.strip()
        don_hang_hien_tai["sdt_nguoi_nhan"] = sdt_nguoi_nhan.strip()
        don_hang_hien_tai["dia_chi_giao"] = dia_chi_giao.strip()
        don_hang_hien_tai["note"] = note.strip()

        
        ten_nguoi_gui_xu_ly = don_hang_hien_tai["ten_nguoi_gui"].strip().title()
        
        ten_nguoi_nhan_xu_ly = don_hang_hien_tai["ten_nguoi_nhan"].strip().title()
        
        dia_chi_lay_xu_ly = " ".join(don_hang_hien_tai["dia_chi_lay"].strip().split())
        
        dia_chi_giao_xu_ly = " ".join(don_hang_hien_tai["dia_chi_giao"].strip().split())
        
        ghi_chu_xu_ly = don_hang_hien_tai["note"].strip()
        
        ghi_chu_do_dai = len(ghi_chu_xu_ly)
        
        ghi_chu_so_tu = len(ghi_chu_xu_ly.split())
        
        ghi_chu_thuong = ghi_chu_xu_ly.lower()
        
        ghi_chu_hoa = ghi_chu_xu_ly.upper()
        
        sdt_gui_an = ""
        sdt_nhan_an = ""
        
        sdt_gui_raw = don_hang_hien_tai["sdt_nguoi_gui"]
        if len(sdt_gui_raw) == 10 and sdt_gui_raw.isdigit():
            sdt_gui_an = sdt_gui_raw[:3] + "*****" + sdt_gui_raw[8:]
        else:
            sdt_gui_an = "SDT khong hop le"
            
        sdt_nhan_raw = don_hang_hien_tai["sdt_nguoi_nhan"]
        if len(sdt_nhan_raw) == 10 and sdt_nhan_raw.isdigit():
            sdt_nhan_an = sdt_nhan_raw[:3] + "*****" + sdt_nhan_raw[8:]
        else:
            sdt_nhan_an = "SDT khong hop le"

        print("\n--- KET QUA XU LY ---")
        print(f"Ten nguoi gui: {ten_nguoi_gui_xu_ly}")
        print(f"Ten nguoi nhan: {ten_nguoi_nhan_xu_ly}")
        print(f"Dia chi lay: {dia_chi_lay_xu_ly}")
        print(f"Dia chi giao: {dia_chi_giao_xu_ly}")
        print(f"Ghi chu: {ghi_chu_xu_ly}")
        print(f"Do dai ghi chu: {ghi_chu_do_dai}")
        print(f"So luong tu trong ghi chu: {ghi_chu_so_tu}")
        print(f"Ghi chu (chu thuong): {ghi_chu_thuong}")
        print(f"Ghi chu (chu HOA): {ghi_chu_hoa}")
        print(f"SDT nguoi gui (da an): {sdt_gui_an}")
        print(f"SDT nguoi nhan (da an): {sdt_nhan_an}")

    elif lua_chon == 2:
        print("\n--- CHUC NANG 2: CHUAN HOA MA DON HANG ---")
        ma_don_hang_input = input("Nhap ma don hang: ")
        
        if not ma_don_hang_input or ma_don_hang_input.strip() == "":
            print("Ma don hang khong duoc bo trong.")
            continue
        
        ma_goc = ma_don_hang_input.strip()
        
        
        ma_chuan_hoa = ma_goc.strip().replace(" ", "-").upper()
        
        if not ma_chuan_hoa.startswith("GRAB-"):
            ma_chuan_hoa = "GRAB-" + ma_chuan_hoa
        
        print(f"Ma don hang ban dau: {ma_goc}")
        print(f"Ma don hang sau khi chuan hoa: {ma_chuan_hoa}")

    elif lua_chon == 3:
        print("\n--- CHUC NANG 3: AN SDT KHACH HANG ---")
        
        sdt_input = input("Nhap so dien thoai can an: ")
        
        if not sdt_input or sdt_input.strip() == "":
            print("SDT khong duoc bo trong.")
            continue
        
        sdt_raw = sdt_input.strip()
        
        if not sdt_raw.isdigit():
            print("SDT khong hop le: SDT chi duoc chua chu so.")
            continue
        elif len(sdt_raw) != 10:
            print("SDT khong hop le: SDT phai co dung 10 ky tu.")
            continue
        else:
            sdt_an = sdt_raw[:3] + "*****" + sdt_raw[8:]
            print(f"SDT sau khi an: {sdt_an}")

    elif lua_chon == 4:
        print("\n--- CHUC NANG 4: TIM KIEM VA THAY THE TU KHOA ---")
        
        if not don_hang_hien_tai["note"]:
            print("Chua co ghi chu giao hang de tim kiem.")
            continue

        ghi_chu_hien_tai = don_hang_hien_tai["note"]
        
        tu_can_tim = input("Nhap tu khoa can tim: ")
        tu_thay_the = input("Nhap tu khoa thay the: ")
        
        if tu_can_tim not in ghi_chu_hien_tai:
            print(f"Khong tim thay tu khoa '{tu_can_tim}' trong ghi chu.")
        else:
            so_lan_xuat_hien = ghi_chu_hien_tai.count(tu_can_tim)
            
            ghi_chu_moi = ghi_chu_hien_tai.replace(tu_can_tim, tu_thay_the)
            
            print(f"So lan xuat hien cua tu khoa: {so_lan_xuat_hien}")
            print(f"Ghi chu sau khi thay the: {ghi_chu_moi}")
            
            don_hang_hien_tai["note"] = ghi_chu_moi

    elif lua_chon == 5:
        print("Thoat chuong trinh")
        break