"""PHẦN BÀI THÀNH VIÊN 3 (TV3): Giải mã Caesar, Tích hợp chạy chung & Kiểm thử toàn hệ thống.

Đề tài 5: Mã Hóa Caesar Đơn Giản — Môn Nhập môn Lập trình (Nhóm 1)
Cách chạy:
    - Chạy chương trình chính (demo trên lớp): bấm nút Run (▶) hoặc gõ:
          py tv3_giai_ma_va_kiem_thu.py
    - Chạy bộ 16 kịch bản kiểm thử tự động:
          py tv3_giai_ma_va_kiem_thu.py --test
"""

import sys

from tv1_menu_va_nhap_lieu import (
    chon_chuc_nang,
    hien_thi_menu,
    kiem_tra_chuoi,
    kiem_tra_khoa,
    nhap_khoa,
    nhap_van_ban,
)
from tv2_ma_hoa import ma_hoa_caesar

SO_KY_TU = 26        # Bảng chữ cái tiếng Anh gồm 26 ký tự (a -> z)
MA_CHU_A = ord("a")  # Mã ASCII của ký tự 'a' là 97


def giai_ma_caesar(van_ban_ma, khoa):
    """Giải mã chuỗi chữ thường a-z bằng cách dịch mỗi ký tự về phía trước 'khoa' vị trí."""
    do_dich = khoa % SO_KY_TU
    danh_sach_ket_qua = []

    for ky_tu in van_ban_ma:
        vi_tri_cu = ord(ky_tu) - MA_CHU_A
        # Trong Python, phép trừ rồi chia dư % 26 luôn cho số không âm thuộc [0, 25]
        vi_tri_moi = (vi_tri_cu - do_dich) % SO_KY_TU
        ky_tu_moi = chr(MA_CHU_A + vi_tri_moi)
        danh_sach_ket_qua.append(ky_tu_moi)

    return "".join(danh_sach_ket_qua)


def chay_chuong_trinh():
    """Ghép tích hợp TV1 (Menu + Nhập liệu) + TV2 (Mã hóa) + TV3 (Giải mã) để chạy chương trình."""
    while True:
        hien_thi_menu()
        chon = chon_chuc_nang()

        if chon == "1":
            van_ban = nhap_van_ban()
            khoa = nhap_khoa()
            ket_qua = ma_hoa_caesar(van_ban, khoa)
            print(f">>> KẾT QUẢ MÃ HÓA: {ket_qua}")
        elif chon == "2":
            van_ban_ma = nhap_van_ban()
            khoa = nhap_khoa()
            ket_qua = giai_ma_caesar(van_ban_ma, khoa)
            print(f">>> KẾT QUẢ GIẢI MÃ: {ket_qua}")
        elif chon == "0":
            print("Cảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
            break
        else:
            print("[LOI] Lựa chọn không hợp lệ! Vui lòng chỉ nhập 1, 2 hoặc 0.")


def chay_kiem_thu():
    """Chạy tự động toàn bộ 16 Test Case (TC01 - TC16) bằng Python cơ bản."""
    print("====================================================================")
    print("     KẾT QUẢ KIỂM THỬ TỰ ĐỘNG HỆ THỐNG MÃ HÓA CAESAR (TV3)")
    print("====================================================================")

    # Danh sách các ca kiểm thử: (Mã TC, Mô tả, Kết quả thực tế, Kết quả mong đợi)
    danh_sach_test = [
        ("TC01", "Mã hóa chuẩn ('abc', k=3)", ma_hoa_caesar("abc", 3), "def"),
        ("TC02", "Mã hóa xoay vòng cuối bảng ('xyz', k=3)", ma_hoa_caesar("xyz", 3), "abc"),
        ("TC03", "Giải mã chuẩn ('def', k=3)", giai_ma_caesar("def", 3), "abc"),
        ("TC04", "Giải mã xoay vòng đầu bảng ('abc', k=3)", giai_ma_caesar("abc", 3), "xyz"),
        ("TC05", "Khóa biên k = 0 ('hello', k=0)", ma_hoa_caesar("hello", 0), "hello"),
        ("TC06", "Khóa biên k = 26 ('hello', k=26)", ma_hoa_caesar("hello", 26), "hello"),
        ("TC07", "Khóa lớn hơn 26 ('abc', k=29)", ma_hoa_caesar("abc", 29), "def"),
        ("TC08", "Khóa âm k = -3 (mã hóa 'abc' & giải mã 'abc')", (ma_hoa_caesar("abc", -3), giai_ma_caesar("abc", -3)), ("xyz", "def")),
        ("TC09", "Ngoại lệ chuỗi có khoảng trắng ('hello world')", kiem_tra_chuoi("hello world"), False),
        ("TC10", "Ngoại lệ chữ hoa/số/ký tự đặc biệt ('Hello123@')", kiem_tra_chuoi("Hello123@"), False),
        ("TC11", "Ngoại lệ dấu tiếng Việt ('chào') & chuỗi rỗng ('')", (kiem_tra_chuoi("chào"), kiem_tra_chuoi("")), (False, False)),
        ("TC12", "Ngoại lệ khóa không nguyên ('ba', '3.5') vs ('3')", (kiem_tra_khoa("ba"), kiem_tra_khoa("3.5"), kiem_tra_khoa("3")), (False, False, True)),
        ("TC14", "Khóa rất lớn (k=1000003) & âm lớn (k=-999999)", (ma_hoa_caesar("abc", 1000003), giai_ma_caesar(ma_hoa_caesar("caesar", -999999), -999999)), (ma_hoa_caesar("abc", 1000003 % 26), "caesar")),
        ("TC15", "Mã hóa toàn bộ 26 chữ cái a..z (k=3)", ma_hoa_caesar("abcdefghijklmnopqrstuvwxyz", 3), "defghijklmnopqrstuvwxyzabc"),
        ("TC16", "Giải mã toàn bộ 26 chữ cái a..z (k=3)", giai_ma_caesar("defghijklmnopqrstuvwxyzabc", 3), "abcdefghijklmnopqrstuvwxyz"),
    ]

    # Thêm TC13: Kiểm thử thuộc tính khả nghịch (mã hóa rồi giải mã lại) trên k từ -50 đến 50
    kha_nghich_dung = True
    cac_chuoi_mau = ["a", "z", "abc", "xyz", "caesar", "nhapmonlaptrinh"]
    for chuoi in cac_chuoi_mau:
        for k in range(-50, 51):
            ban_ma = ma_hoa_caesar(chuoi, k)
            ban_ro = giai_ma_caesar(ban_ma, k)
            if ban_ro != chuoi:
                kha_nghich_dung = False
    danh_sach_test.insert(12, ("TC13", "Khả nghịch: giải mã(mã hóa(s, k), k) == s (k=-50..50)", kha_nghich_dung, True))

    so_dat = 0
    for ma_tc, mo_ta, thuc_te, mong_doi in danh_sach_test:
        if thuc_te == mong_doi:
            so_dat = so_dat + 1
            trang_thai = "ĐẠT"
        else:
            trang_thai = "KHÔNG ĐẠT"
        print(f"[{trang_thai:^9}] {ma_tc} | {mo_ta}")
        if trang_thai != "ĐẠT":
            print(f"            -> Mong đợi: {mong_doi} | Thực tế: {thuc_te}")

    tong = len(danh_sach_test)
    print("--------------------------------------------------------------------")
    print(f"TỔNG KẾT: {so_dat}/{tong} Test Case ĐẠT ({so_dat * 100 // tong}%)")
    print("====================================================================")
    return so_dat == tong


if __name__ == "__main__":
    if "--test" in sys.argv:
        tat_ca_dat = chay_kiem_thu()
        if not tat_ca_dat:
            sys.exit(1)
    else:
        chay_chuong_trinh()
