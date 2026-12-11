"""CHƯƠNG TRÌNH HOÀN CHỈNH: MÃ HÓA CAESAR ĐƠN GIẢN (ĐỀ TÀI 5 - NHÓM 1).

Môn học: Nhập môn Lập trình — Trường Đại học Lạc Hồng (Khoa CNTT)
Cách chạy: Bấm nút Run (▶) trực tiếp hoặc gõ: py chuong_trinh_caesar_hoan_chinh.py
(Phần kiểm thử tự động đã được tách riêng sang file: kiem_thu_tu_dong.py)
"""

# ==============================================================================
# HẰNG SỐ DÙNG CHUNG
# ==============================================================================
SO_KY_TU = 26        # Bảng chữ cái tiếng Anh có 26 chữ (từ 'a' đến 'z')
MA_CHU_A = ord("a")  # Mã số ASCII của chữ 'a' là 97


# ==============================================================================
# PHẦN 1 (TV1 — Ngô Võ Nam): MENU & KIỂM TRA DỮ LIỆU ĐẦU VÀO
# ==============================================================================
def hien_thi_menu():
    """In Menu gồm 2 chức năng chính (1, 2) và phím Thoát (0)."""
    print("\n==============================================")
    print("     CHƯƠNG TRÌNH MÃ HÓA CAESAR ĐƠN GIẢN")
    print("==============================================")
    print("  1. Mã hóa văn bản")
    print("  2. Giải mã văn bản")
    print("  0. Thoát chương trình")
    print("----------------------------------------------")


def chon_chuc_nang():
    """Đọc lựa chọn từ bàn phím (.strip() bỏ khoảng trắng thừa hai đầu)."""
    return input("Chọn chức năng (0-2): ").strip()


def kiem_tra_chuoi(van_ban):
    """Trả về True nếu chuỗi không rỗng và chỉ gồm chữ cái thường a-z."""
    if len(van_ban) == 0:
        return False

    for ky_tu in van_ban:
        # So sánh trực tiếp 'a'..'z' để chặn khoảng trắng, chữ hoa, số và dấu tiếng Việt
        if ky_tu < "a" or ky_tu > "z":
            return False

    return True


def nhap_van_ban():
    """Lặp yêu cầu nhập chuỗi cho đến khi đúng định dạng a-z."""
    while True:
        van_ban = input("Nhập chuỗi văn bản (a-z, không dấu, không khoảng trắng): ")
        if kiem_tra_chuoi(van_ban):
            return van_ban
        print(
            "[LOI] Chuỗi không hợp lệ! Chỉ nhập chữ cái tiếng Anh viết thường (a-z), "
            "không dấu, không khoảng trắng và không để trống."
        )


def kiem_tra_khoa(chuoi_k):
    """Trả về True nếu chuỗi có thể đổi thành số nguyên."""
    try:
        int(chuoi_k.strip())
        return True
    except ValueError:
        return False


def nhap_khoa():
    """Lặp yêu cầu nhập khóa k là số nguyên (dùng try/except để không bị lỗi chương trình)."""
    while True:
        chuoi_k = input("Nhập khóa dịch chuyển k (số nguyên): ").strip()
        try:
            khoa = int(chuoi_k)
            return khoa
        except ValueError:
            print("[LOI] Khóa k phải là số nguyên (ví dụ: 3, 0, -3)! Vui lòng nhập lại.")


# ==============================================================================
# PHẦN 2 (TV2 — Nguyễn Văn An): THUẬT TOÁN MÃ HÓA CAESAR
# ==============================================================================
def ma_hoa_caesar(van_ban, khoa):
    """Dịch chuyển mỗi ký tự về phía sau 'khoa' vị trí (xoay vòng 26 chữ cái)."""
    # Rút gọn khóa về 0..25 (trong Python, phép % 26 xử lý đúng cả k = 0, k > 26 và k < 0)
    do_dich = khoa % SO_KY_TU
    danh_sach_ket_qua = []

    for ky_tu in van_ban:
        vi_tri_cu = ord(ky_tu) - MA_CHU_A              # Đổi 'a'..'z' thành số 0..25
        vi_tri_moi = (vi_tri_cu + do_dich) % SO_KY_TU  # Dịch xuôi và xoay vòng 26
        ky_tu_moi = chr(MA_CHU_A + vi_tri_moi)         # Đổi ngược số 0..25 về chữ cái
        danh_sach_ket_qua.append(ky_tu_moi)            # Thêm chữ cái mới vào danh sách

    # Ghép tất cả chữ cái trong danh sách thành 1 chuỗi hoàn chỉnh
    return "".join(danh_sach_ket_qua)


# ==============================================================================
# PHẦN 3 (TV3 — Nguyễn Quỳnh Như): THUẬT TOÁN GIẢI MÃ & CHẠY CHƯƠNG TRÌNH
# ==============================================================================
def giai_ma_caesar(van_ban_ma, khoa):
    """Dịch chuyển mỗi ký tự về phía trước 'khoa' vị trí (xoay vòng 26 chữ cái)."""
    do_dich = khoa % SO_KY_TU
    danh_sach_ket_qua = []

    for ky_tu in van_ban_ma:
        vi_tri_cu = ord(ky_tu) - MA_CHU_A              # Đổi 'a'..'z' thành số 0..25
        vi_tri_moi = (vi_tri_cu - do_dich) % SO_KY_TU  # Dịch ngược và xoay vòng 26
        ky_tu_moi = chr(MA_CHU_A + vi_tri_moi)         # Đổi ngược số 0..25 về chữ cái
        danh_sach_ket_qua.append(ky_tu_moi)            # Thêm chữ cái mới vào danh sách

    # Ghép tất cả chữ cái trong danh sách thành 1 chuỗi hoàn chỉnh
    return "".join(danh_sach_ket_qua)


def chay_chuong_trinh():
    """Vòng lặp chính chạy Menu: (1) Mã hóa, (2) Giải mã, (0) Thoát."""
    while True:
        hien_thi_menu()
        chon = chon_chuc_nang()

        if chon == "1":
            van_ban = nhap_van_ban()
            khoa = nhap_khoa()
            ket_qua = ma_hoa_caesar(van_ban, khoa)
            print(">>> KẾT QUẢ MÃ HÓA:", ket_qua)
        elif chon == "2":
            van_ban_ma = nhap_van_ban()
            khoa = nhap_khoa()
            ket_qua = giai_ma_caesar(van_ban_ma, khoa)
            print(">>> KẾT QUẢ GIẢI MÃ:", ket_qua)
        elif chon == "0":
            print("Cảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
            break
        else:
            print("[LOI] Lựa chọn không hợp lệ! Vui lòng chỉ nhập 1, 2 hoặc 0.")


# Chỉ chạy Menu khi mở trực tiếp file này (không tự chạy khi file kiem_thu_tu_dong.py import vào)
if __name__ == "__main__":
    chay_chuong_trinh()
