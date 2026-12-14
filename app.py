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
    pass


def thanh_toan(tien_khach_dua):
    pass


if __name__ == "__main__":
    print("Đặt món căng tin")