"""PHẦN BÀI THÀNH VIÊN 2 (TV2): Thuật toán Mã hóa Caesar xoay vòng 26 ký tự.

Đề tài 5: Mã Hóa Caesar Đơn Giản — Môn Nhập môn Lập trình (Nhóm 1)
Nguyên lý toán học:
    - Ánh xạ chữ thường 'a'..'z' về chỉ số 0..25 bằng: ord(ky_tu) - ord('a')
    - Dịch chuyển xuôi k vị trí xoay vòng 26 ký tự:    (vi_tri_cu + do_dich) % 26
    - Đổi ngược từ chỉ số 0..25 sang chữ cái 'a'..'z': chr(ord('a') + vi_tri_moi)
    - Gom kết quả vào list rồi nối bằng "".join(...) để đạt hiệu năng O(n).
"""

SO_KY_TU = 26        # Bảng chữ cái tiếng Anh gồm 26 ký tự (a -> z)
MA_CHU_A = ord("a")  # Mã ASCII của ký tự 'a' là 97


def ma_hoa_caesar(van_ban, khoa):
    """Mã hóa chuỗi chữ thường a-z bằng cách dịch mỗi ký tự về phía sau 'khoa' vị trí."""
    # Rút gọn khóa về đoạn [0, 25]. Trong Python, phép % 26 xử lý đúng cả k = 0, k > 26 và k < 0.
    do_dich = khoa % SO_KY_TU
    danh_sach_ket_qua = []

    for ky_tu in van_ban:
        vi_tri_cu = ord(ky_tu) - MA_CHU_A
        vi_tri_moi = (vi_tri_cu + do_dich) % SO_KY_TU
        ky_tu_moi = chr(MA_CHU_A + vi_tri_moi)
        danh_sach_ket_qua.append(ky_tu_moi)

    return "".join(danh_sach_ket_qua)


if __name__ == "__main__":
    print("=== CHẠY THỬ RIÊNG MODULE TV2 (MÃ HÓA CAESAR) ===")
    cac_vi_du = [
        ("abc", 3),
        ("xyz", 3),
        ("hello", 0),
        ("hello", 26),
        ("abc", 29),
        ("abc", -3),
    ]
    for ban_ro, k in cac_vi_du:
        ban_ma = ma_hoa_caesar(ban_ro, k)
        print(f"Bản rõ: '{ban_ro}' | Khóa k = {k:>3} -> Bản mã: '{ban_ma}'")
