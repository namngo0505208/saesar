# 🔒 Đề tài 5: Mã Hóa Caesar Đơn Giản (Caesar Cipher)

> **Đồ án cuối kỳ học phần Nhập môn Lập trình**  
> **Trường Đại học Lạc Hồng — Khoa Công nghệ Thông tin** (`Lớp 26CT111`)  
> **Giảng viên hướng dẫn:** Thầy Đoàn Thiện Minh (`dtminh@lhu.edu.vn`)  
> **Thời gian thực hiện:** `07/11/2026 – 11/12/2026` (5 tuần / 35 ngày)  
> **Ngôn ngữ lập trình:** Python 3 (thuần chuẩn, không cần cài thêm thư viện ngoài)

---

## 1. Giới thiệu đề tài

**Mật mã Caesar (Caesar Cipher)** là một trong những kỹ thuật mã hóa thay thế cổ điển đơn giản và lâu đời nhất trong lịch sử mật mã học. Thuật toán hoạt động bằng cách dịch chuyển từng chữ cái trong bảng chữ cái tiếng Anh (`a`–`z`, 26 ký tự) đi một khoảng cố định gọi là **khóa dịch chuyển** `k` theo cơ chế **xoay vòng (modulo 26)**.

Chương trình được xây dựng trên giao diện dòng lệnh (**Console**) bằng Python cơ bản, đáp ứng đầy đủ các yêu cầu của **Đề tài 5**:
- Menu điều hướng rõ ràng gồm 2 chức năng chính: **(1) Mã hóa văn bản**, **(2) Giải mã văn bản** và phím **(0) Thoát chương trình**.
- Kiểm soát chặt dữ liệu đầu vào: chỉ chấp nhận chuỗi chữ cái tiếng Anh viết thường (`a`–`z`), không dấu, không khoảng trắng, không rỗng; khóa `k` là số nguyên bất kỳ (`k = 0`, `k = 26`, `k > 26`, `k < 0`).
- Tự động báo `[LOI]` và yêu cầu nhập lại khi nhập sai định dạng hoặc sai kiểu khóa, bảo đảm chương trình không bao giờ bị sập (crash).

---

## 2. Thành viên nhóm & Phân công nhiệm vụ (20% / thành viên)

| Mã TV | Họ và tên sinh viên | MSSV | Vai trò chính trong đồ án | GitHub | Tỷ trọng |
| :---: | :--- | :---: | :--- | :--- | :---: |
| **TV1** | Ngô Võ Nam *(Nhóm trưởng)* | `126000170` | Quản trị GitHub, Khảo sát yêu cầu, Menu & Kiểm tra đầu vào (`Ch.1, 2.1–2.3`) | [@namngo0505208](https://github.com/namngo0505208) | 20% |
| **TV2** | Nguyễn Văn An | `126000164` | Thuật toán Mã hóa Caesar & 7 Sơ đồ / Lưu đồ Draw.io (`Mục 2.4 & Ch.3`) | [@Andrew12126](https://github.com/Andrew12126) | 20% |
| **TV3** | Nguyễn Quỳnh Như | `126000401` | Thuật toán Giải mã Caesar, Tích hợp & Kiểm thử 16 Test Case (`Ch.4`) | [@qiunhnhuw](https://github.com/qiunhnhuw) | 20% |
| **TV4** | Đỗ Ngọc Thanh Tâm | `126000343` | Kiểm thử chéo, Đánh giá kết luận & Chuẩn hóa Báo cáo Word (`Ch.5, TLTK, Phụ lục`) | [@ymy2742008-ui](https://github.com/ymy2742008-ui) | 20% |
| **TV5** | Nguyễn Phạm Phương Anh | `126000345` | Thiết kế Slide đúng Template giảng viên, Video Demo & Tổng hợp tài liệu | [@Panh234](https://github.com/Panh234) | 20% |

---

## 3. Nguyên lý toán học & Độ phức tạp thuật toán

Mỗi chữ cái thường `a`..`z` có mã ASCII liên tiếp từ `97` (`ord('a')`) đến `122` (`ord('z')`). Ta quy đổi mỗi ký tự về chỉ số `vi_tri_cu = ord(ky_tu) - ord('a')` thuộc `{0, 1, ..., 25}` và chuẩn hóa khóa `do_dich = khoa % 26`:

- **Mã hóa (dịch xuôi `k` vị trí):**
  ```python
  vi_tri_moi = (vi_tri_cu + do_dich) % 26
  ky_tu_moi = chr(ord("a") + vi_tri_moi)
  ```
- **Giải mã (dịch ngược `k` vị trí):**
  ```python
  vi_tri_moi = (vi_tri_cu - do_dich) % 26
  ky_tu_moi = chr(ord("a") + vi_tri_moi)
  ```
- **Ưu điểm cài đặt:**
  - Trong Python, phép chia lấy dư `% 26` luôn trả về kết quả trong đoạn `[0, 25]` kể cả với khóa âm (`-3 % 26 == 23`) hay khóa lớn (`29 % 26 == 3`), giúp xử lý gọn mọi trường hợp biên mà không cần nhiều nhánh `if`.
  - Dùng `list` + `.append()` + `"".join()` thay cho cộng chuỗi lặp `+=` giúp đạt độ phức tạp **thời gian $O(n)$** và **bộ nhớ $O(n)$**.

---

## 4. Cấu trúc kho lưu trữ

```text
saesar/
├── README.md                              # Tài liệu giới thiệu, hướng dẫn chạy & kiểm thử dự án
├── chuong_trinh_caesar_hoan_chinh.py      # Bản đóng gói 1 tệp hoàn chỉnh (TV1 + TV2 + TV3) phục vụ Demo & Video
├── tv1_menu_va_nhap_lieu.py               # Module TV1: Giao diện Menu (1/2/0) & kiểm tra đầu vào a-z, khóa k
├── tv2_ma_hoa.py                          # Module TV2: Hàm ma_hoa_caesar(van_ban, khoa) xoay vòng % 26
├── tv3_giai_ma_va_kiem_thu.py             # Module TV3: Hàm giai_ma_caesar(), tích hợp chạy chung & 16 Test Case
├── diagrams/                              # 7 tệp nguồn mô hình hóa & lưu đồ thuật toán Draw.io (CK4)
│   ├── 01_mo_hinh_phan_tich_yeu_cau.drawio
│   ├── 02_kien_truc_he_thong.drawio
│   ├── 03_mo_hinh_giao_dien_console.drawio
│   ├── 04_luu_do_menu_chinh.drawio
│   ├── 05_luu_do_kiem_tra_dau_vao.drawio
│   ├── 06_luu_do_ham_ma_hoa.drawio
│   ├── 07_luu_do_ham_giai_ma.drawio
│   └── png/                               # Bộ 7 ảnh PNG độ phân giải cao xem trực tiếp trên GitHub
└── docs/                                  # Báo cáo Word theo Mẫu Trường ĐH Lạc Hồng
    ├── Baocao_nhom06_26CT111.docx         # Báo cáo tổng hợp toàn văn của nhóm
    ├── TV1_Chuong1_Va_Chuong2.docx
    └── TV2_Muc2.4_Chuong3.docx
```

---

## 5. Hướng dẫn cài đặt & Chạy chương trình

### Yêu cầu môi trường
- Đã cài đặt **Python 3.8+** (đã kiểm chứng ổn định trên **Python 3.14.5**).
- Không cần cài đặt bất kỳ gói `pip` hay thư viện bên ngoài nào.

### Bước 1: Tải mã nguồn về máy
```bash
git clone https://github.com/namngo0505208/saesar.git
cd saesar
```

### Bước 2: Chạy chương trình (Demo Console)
* **Cách 1 — Chạy bản đóng gói 1 tệp (khuyên dùng khi Demo / Quay video):**
  ```bash
  python chuong_trinh_caesar_hoan_chinh.py
  # Trên Windows nếu dùng Python Launcher:
  py chuong_trinh_caesar_hoan_chinh.py
  ```
* **Cách 2 — Chạy bản tích hợp 3 module (`TV1 → TV2 → TV3`):**
  ```bash
  py tv3_giai_ma_va_kiem_thu.py
  ```

### Minh họa phiên chạy thực tế
```text
==============================================
     CHƯƠNG TRÌNH MÃ HÓA CAESAR ĐƠN GIẢN
==============================================
  1. Mã hóa văn bản
  2. Giải mã văn bản
  0. Thoát chương trình
----------------------------------------------
Chọn chức năng (0-2): 1
Nhập chuỗi văn bản (a-z, không dấu, không khoảng trắng): xyz
Nhập khóa dịch chuyển k (số nguyên): 3
>>> KẾT QUẢ MÃ HÓA: abc

Chọn chức năng (0-2): 2
Nhập chuỗi văn bản (a-z, không dấu, không khoảng trắng): Hello 123
[LOI] Chuỗi không hợp lệ! Chỉ nhập chữ cái tiếng Anh viết thường (a-z), không dấu, không khoảng trắng và không để trống.
Nhập chuỗi văn bản (a-z, không dấu, không khoảng trắng): abc
Nhập khóa dịch chuyển k (số nguyên): ba
[LOI] Khóa k phải là số nguyên (ví dụ: 3, 0, -3)! Vui lòng nhập lại.
Nhập khóa dịch chuyển k (số nguyên): 3
>>> KẾT QUẢ GIẢI MÃ: xyz

Chọn chức năng (0-2): 0
Cảm ơn bạn đã sử dụng chương trình. Tạm biệt!
```

### Bước 3: Chạy kiểm thử tự động (16 Test Case)
```bash
py tv3_giai_ma_va_kiem_thu.py --test
```

---

## 6. Hệ thống 7 sơ đồ & Lưu đồ thuật toán (`diagrams/`)

Toàn bộ 7 sơ đồ được thiết kế bằng **Draw.io** (`app.diagrams.net`) theo chuẩn ký hiệu sơ đồ khối (Oval, Hình bình hành, Hình chữ nhật, Hình thoi) đáp ứng 100% chức năng chương trình (tiêu chí **CK4**):

| STT | Tên sơ đồ / lưu đồ | Tệp nguồn `.drawio` | Ảnh xem nhanh `.png` | Vị trí báo cáo |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Mô hình phân tích yêu cầu (`FR1–FR5`, `NFR1–NFR4`) | [01_mo_hinh_phan_tich_yeu_cau.drawio](diagrams/01_mo_hinh_phan_tich_yeu_cau.drawio) | [Xem ảnh](diagrams/png/01_mo_hinh_phan_tich_yeu_cau.png) | Mục 2.4 & Slide 7 |
| 2 | Sơ đồ kiến trúc liền mạch hệ thống | [02_kien_truc_he_thong.drawio](diagrams/02_kien_truc_he_thong.drawio) | [Xem ảnh](diagrams/png/02_kien_truc_he_thong.png) | Mục 3.1 & Slide 11a |
| 3 | Mô hình minh họa giao diện Console | [03_mo_hinh_giao_dien_console.drawio](diagrams/03_mo_hinh_giao_dien_console.drawio) | [Xem ảnh](diagrams/png/03_mo_hinh_giao_dien_console.png) | Mục 3.2 & Slide 10 |
| 4 | Lưu đồ thuật toán Menu chính (`1 / 2 / 0`) | [04_luu_do_menu_chinh.drawio](diagrams/04_luu_do_menu_chinh.drawio) | [Xem ảnh](diagrams/png/04_luu_do_menu_chinh.png) | Mục 3.4 & Slide 11b |
| 5 | Lưu đồ kiểm tra dữ liệu đầu vào (`a–z` & khóa `k`) | [05_luu_do_kiem_tra_dau_vao.drawio](diagrams/05_luu_do_kiem_tra_dau_vao.drawio) | [Xem ảnh](diagrams/png/05_luu_do_kiem_tra_dau_vao.png) | Mục 3.4 & Slide 11b |
| 6 | Lưu đồ hàm Mã hóa Caesar (`ma_hoa_caesar`) | [06_luu_do_ham_ma_hoa.drawio](diagrams/06_luu_do_ham_ma_hoa.drawio) | [Xem ảnh](diagrams/png/06_luu_do_ham_ma_hoa.png) | Mục 3.4 & Slide 11c |
| 7 | Lưu đồ hàm Giải mã Caesar (`giai_ma_caesar`) | [07_luu_do_ham_giai_ma.drawio](diagrams/07_luu_do_ham_giai_ma.drawio) | [Xem ảnh](diagrams/png/07_luu_do_ham_giai_ma.png) | Mục 3.4 & Slide 11c |

![Sơ đồ kiến trúc hệ thống Mã Hóa Caesar](diagrams/png/02_kien_truc_he_thong.png)

---

## 7. Kết quả kiểm thử hệ thống (16 / 16 Test Case — 100% ĐẠT)

| Nhóm kiểm thử | Mã TC | Nội dung kiểm chứng | Kết quả |
| :--- | :---: | :--- | :---: |
| **Tình huống chuẩn & Xoay vòng** | `TC01–TC04` | Mã hóa (`'abc'→'def'`, `'xyz'→'abc'`) và Giải mã (`'def'→'abc'`, `'abc'→'xyz'`) với `k = 3` | ✅ ĐẠT |
| **Trường hợp biên khóa `k`** | `TC05–TC08` | Khóa `k = 0`, `k = 26`, khóa lớn `k = 29` (tương đương `k = 3`), khóa âm `k = -3` | ✅ ĐẠT |
| **Ngoại lệ dữ liệu đầu vào** | `TC09–TC12` | Chặn khoảng trắng (`'hello world'`), chữ hoa/số/ký tự đặc biệt (`'Hello123@'`), tiếng Việt có dấu (`'chào'`), chuỗi rỗng (`''`), khóa không nguyên (`'ba'`, `'3.5'`) | ✅ ĐẠT |
| **Khả nghịch & Kiểm thử toàn bảng** | `TC13–TC16` | Kiểm tra `giai_ma(ma_hoa(s, k), k) == s` trên **606 tổ hợp** (`k = -50..50`), khóa rất lớn (`1000003`, `-999999`), toàn bộ 26 chữ cái `a..z` | ✅ ĐẠT |

---

## 8. Tài liệu & Liên kết quản lý dự án

- **Bảng kế hoạch, phân công & theo dõi tiến độ (07/11 – 11/12/2026):** [Google Sheets Tiến độ Nhóm](https://docs.google.com/spreadsheets/d/1Z74GMmbx62LUdPsG6Et6JmWkTBwxwyrIEedF0vtxcDc/edit?gid=1858274605#gid=1858274605)
- **Báo cáo toàn văn Word:** [`docs/Baocao_nhom06_26CT111.docx`](docs/Baocao_nhom06_26CT111.docx)
