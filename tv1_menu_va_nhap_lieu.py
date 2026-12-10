"""PHẦN BÀI THÀNH VIÊN 1 (TV1): Menu điều hướng & Kiểm tra dữ liệu đầu vào.

Đề tài 5: Mã Hóa Caesar Đơn Giản — Môn Nhập môn Lập trình (Nhóm 1)
Kiến thức Python sử dụng: biến, hàm (def), vòng lặp (while, for), điều kiện (if),
chuỗi (str) và bắt lỗi ép kiểu (try / except ValueError).
"""


def hien_thi_menu():
    """In giao diện Menu gồm 2 chức năng chính (1, 2) và phím Thoát (0)."""
    print("\n==============================================")
    print("     CHƯƠNG TRÌNH MÃ HÓA CAESAR ĐƠN GIẢN")
    print("==============================================")
    print("  1. Mã hóa văn bản")
    print("  2. Giải mã văn bản")
    print("  0. Thoát chương trình")
    print("----------------------------------------------")


def chon_chuc_nang():
    """Nhận lựa chọn chức năng từ bàn phím và bỏ khoảng trắng thừa hai đầu."""
    return input("Chọn chức năng (0-2): ").strip()


def kiem_tra_chuoi(van_ban):
    """Kiểm tra chuỗi có hợp lệ theo đúng yêu cầu Đề tài 5 hay không.

    Điều kiện hợp lệ:
    - Không được để trống (độ dài > 0).
    - Mọi ký tự đều phải là chữ cái tiếng Anh viết thường từ 'a' đến 'z'
      (không có khoảng trắng, chữ hoa, chữ số, ký tự đặc biệt hay dấu tiếng Việt).
    """
    if len(van_ban) == 0:
        return False

    for ky_tu in van_ban:
        # So sánh trực tiếp 'a'..'z' thay vì dùng .isalpha()
        # vì trong Python, chữ tiếng Việt có dấu (như 'ă', 'ế') vẫn làm .isalpha() trả về True.
        if ky_tu < "a" or ky_tu > "z":
            return False

    return True


def nhap_van_ban():
    """Yêu cầu người dùng nhập chuỗi văn bản cho đến khi đúng định dạng."""
    while True:
        van_ban = input("Nhập chuỗi văn bản (a-z, không dấu, không khoảng trắng): ")
        if kiem_tra_chuoi(van_ban):
            return van_ban
        print(
            "[LOI] Chuỗi không hợp lệ! Chỉ được nhập chữ cái tiếng Anh viết thường (a-z), "
            "không dấu, không khoảng trắng và không để trống."
        )


def kiem_tra_khoa(chuoi_k):
    """Kiểm tra một chuỗi có chuyển được thành số nguyên hợp lệ hay không."""
    try:
        int(chuoi_k.strip())
        return True
    except ValueError:
        return False


def nhap_khoa():
    """Yêu cầu người dùng nhập khóa dịch chuyển k là một số nguyên hợp lệ."""
    while True:
        chuoi_k = input("Nhập khóa dịch chuyển k (số nguyên): ").strip()
        try:
            khoa = int(chuoi_k)
            return khoa
        except ValueError:
            print("[LOI] Khóa k phải là một số nguyên (ví dụ: 3, 0, -3)! Vui lòng nhập lại.")


if __name__ == "__main__":
    print("=== CHẠY THỬ RIÊNG MODULE TV1 (MENU & KIỂM TRA ĐẦU VÀO) ===")
    hien_thi_menu()
    vb = nhap_van_ban()
    k = nhap_khoa()
    print(f"Dữ liệu hợp lệ đã nhận -> Chuỗi: '{vb}', Khóa k = {k}")
