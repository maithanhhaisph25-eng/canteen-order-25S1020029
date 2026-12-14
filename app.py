PHI_DONG_GOI = 10000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ


def them_vao_gio(ma_mon, so_luong):
    if not isinstance(so_luong, int) or so_luong <= 0:
        return False

    for item in mon:
        if item["ma"] == ma_mon:
            if item["con_lai"] < so_luong:
                return False
            item["con_lai"] -= so_luong
            gio_hang[ma_mon] = gio_hang.get(ma_mon, 0) + so_luong
            return True

    return False


def xem_gio_hang():
    danh_sach = []
    tong_tien_hang = 0

    for ma_mon, so_luong in gio_hang.items():
        for item in mon:
            if item["ma"] == ma_mon:
                thanh_tien = item["gia"] * so_luong
                tong_tien_hang += thanh_tien
                danh_sach.append({
                    "ma": ma_mon,
                    "ten": item["ten"],
                    "gia": item["gia"],
                    "so_luong": so_luong,
                    "thanh_tien": thanh_tien,
                })
                break

    return {
        "danh_sach": danh_sach,
        "tong_tien_hang": tong_tien_hang,
    }


def thanh_toan(tien_khach_dua):
    if not isinstance(tien_khach_dua, (int, float)) or isinstance(tien_khach_dua, bool) or tien_khach_dua < 0:
        return {"ok": False, "loi": "Tien khach dua khong hop le"}

    gio = xem_gio_hang()
    tong_tien_hang = gio["tong_tien_hang"]
    if not gio["danh_sach"] or tong_tien_hang <= 0:
        return {"ok": False, "loi": "Gio hang dang trong"}

    phi_dong_goi = PHI_DONG_GOI
    tong_thanh_toan = tong_tien_hang + phi_dong_goi

    if tien_khach_dua < tong_thanh_toan:
        return {
            "ok": False,
            "loi": "Tien khach dua chua du",
            "tong_thanh_toan": tong_thanh_toan,
            "thieu": tong_thanh_toan - tien_khach_dua,
        }

    tien_thua = tien_khach_dua - tong_thanh_toan
    return {
        "ok": True,
        "danh_sach": gio["danh_sach"],
        "tong_tien_hang": tong_tien_hang,
        "phi_dong_goi": phi_dong_goi,
        "tong_thanh_toan": tong_thanh_toan,
        "tien_khach_dua": tien_khach_dua,
        "tien_thua": tien_thua,
    }


if __name__ == "__main__":
    print("Đặt món căng tin")
    print("Thêm 2 M01:", them_vao_gio("M01", 2), "| Giỏ:", gio_hang, "| Còn M01:", mon[0]["con_lai"])
    print("Thêm 99 M01:", them_vao_gio("M01", 99), "| Giỏ:", gio_hang)
    print("Thêm 1 M99:", them_vao_gio("M99", 1))
    print("Thêm 0 M02:", them_vao_gio("M02", 0))
    print("Xem giỏ hàng:", xem_gio_hang())