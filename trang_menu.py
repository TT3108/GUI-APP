import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from data import MENU_QUAN, PHU_THU_SIZE, TOPPING_QUAN, MUC_DUONG, MUC_DA

def tao_trang_menu(parent, ham_quay_lai, ham_tao_don_moi_chuyen_trang):
    trang = tk.Frame(parent, padx=15, pady=15, relief="solid", bd=1, bg="#fdf2e9")

    # Quản lý dữ liệu nội bộ
    thong_tin_khach = {"ten": "", "ban": ""}
    danh_sach_coc = []
    danh_sach_rb_phuong_thuc = []
    tien_thanh_toan_cuoi = [0]

    # ==========================================
    # 1. KHUNG TIÊU ĐỀ & ĐIỀU KHIỂN ĐỈNH TRANG
    # ==========================================
    khung_dinh = tk.Frame(trang, bg="#fdf2e9")
    khung_dinh.pack(fill="x", pady=(0, 10))

    btn_quay_lai = tk.Button(
        khung_dinh, text="← Đổi thông tin bàn", font=("Arial", 10, "bold"), 
        bg="#b2dfdb", command=ham_quay_lai
    )
    btn_quay_lai.pack(side="left")

    btn_lam_moi = tk.Button(
        khung_dinh, text="↻ Tạo đơn mới", font=("Arial", 10, "bold"), 
        bg="#ffcc80", command=lambda: reset_toan_bo_don()
    )
    btn_lam_moi.pack(side="right")

    lbl_chao_mung = tk.Label(trang, text="", font=("Arial", 13, "bold"), bg="#14e29d", pady=5)
    lbl_chao_mung.pack(fill="x", pady=(0, 10))

    khung_them = tk.Frame(trang, bg="#fdf2e9")
    khung_them.pack(fill="x", pady=(0, 5))
    tk.Label(khung_them, text="DANH SÁCH MÓN ĐÃ CHỌN:", font=("Arial", 11, "bold"), bg="#fdf2e9").pack(side="left")

    # ==========================================
    # 2. KHUNG CUỘN CHỨA DANH SÁCH CỐC (Canvas + Scrollbar)
    # ==========================================
    khung_ngoai = tk.Frame(trang, bg="#ffffff", bd=1, relief="solid")
    khung_ngoai.pack(fill="both", expand=True, pady=5)

    canvas = tk.Canvas(khung_ngoai, bg="#ffffff", highlightthickness=0)
    scrollbar = ttk.Scrollbar(khung_ngoai, orient="vertical", command=canvas.yview)
    khung_danh_sach = tk.Frame(canvas, bg="#ffffff")

    khung_danh_sach.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas_window = canvas.create_window((0, 0), window=khung_danh_sach, anchor="nw")

    def on_canvas_configure(event):
        canvas.itemconfig(canvas_window, width=event.width)
    canvas.bind("<Configure>", on_canvas_configure)

    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # ==========================================
    # 3. KHUNG TÙY CHỌN THANH TOÁN (Phương thức)
    # ==========================================
    khung_thanh_toan_tong = tk.Frame(trang, bg="#fdf2e9", pady=5)
    khung_thanh_toan_tong.pack(fill="x")

    khung_tuy_chon_tt = tk.Frame(khung_thanh_toan_tong, bg="#fdf2e9")
    khung_tuy_chon_tt.pack(fill="x", pady=5)

    # Phương thức thanh toán
    khung_pt_tt = tk.Frame(khung_tuy_chon_tt, bg="#fdf2e9")
    khung_pt_tt.pack(side="right")

    tk.Label(khung_pt_tt, text="Phương thức:", font=("Arial", 10, "bold"), bg="#fdf2e9").pack(side="left")
    phuong_thuc_var = tk.StringVar(value="Tiền mặt")
    for pt in ["Tiền mặt", "Chuyển khoản QR"]:
        rb_pt = tk.Radiobutton(khung_pt_tt, text=pt, value=pt, variable=phuong_thuc_var, bg="#fdf2e9", font=("Arial", 9))
        rb_pt.pack(side="left", padx=3)
        danh_sach_rb_phuong_thuc.append(rb_pt)

    # Hàng hiển thị tổng tiền và nút bấm thanh toán
    khung_bill_bottom = tk.Frame(khung_thanh_toan_tong, bg="#fdf2e9")
    khung_bill_bottom.pack(fill="x", pady=5)

    lbl_tong_tien = tk.Label(
        khung_bill_bottom, text="TỔNG THANH TOÁN: 0 VNĐ", font=("Arial", 13, "bold"), fg="#2e7d32", bg="#fdf2e9"
    )
    lbl_tong_tien.pack(side="right")

    # ==========================================
    # 4. CÁC HÀM XỬ LÝ TÍNH TOÁN & CỐC NƯỚC
    # ==========================================
    def cap_nhat_tien(event=None):
        tong = 0
        for idx, coc in enumerate(danh_sach_coc):
            coc["lbl_stt"].config(text=f"Cốc {idx + 1}:")
            gia_mon = MENU_QUAN.get(coc["mon_var"].get(), 0)
            tien_size = PHU_THU_SIZE.get(coc["size_var"].get(), 0)
            tien_topping = sum(gia for bien, gia in coc["danh_sach_bien_topping"] if bien.get())

            tien_coc = gia_mon + tien_size + tien_topping
            coc["lbl_gia"].config(text=f"{tien_coc:,} đ")
            tong += tien_coc

        tien_thanh_toan_cuoi[0] = tong
        lbl_tong_tien.config(text=f"TỔNG THANH TOÁN: {tien_thanh_toan_cuoi[0]:,} VNĐ")

    def xoa_coc(coc_can_xoa):
        if len(danh_sach_coc) <= 1:
            messagebox.showwarning("Cảnh báo", "Đơn hàng phải có ít nhất 1 cốc!")
            return
        coc_can_xoa["khung"].destroy()
        danh_sach_coc.remove(coc_can_xoa)
        cap_nhat_tien()

    def them_coc():
        khung_mot_coc = tk.Frame(khung_danh_sach, bg="#ffffff", bd=1, relief="groove")
        khung_mot_coc.pack(fill="x", pady=4, padx=5)

        # Hàng 1: STT, Tên món, Size, Giá, Xóa
        hang_1 = tk.Frame(khung_mot_coc, bg="#ffffff")
        hang_1.pack(fill="x", padx=5, pady=3)

        lbl_stt = tk.Label(hang_1, text="", font=("Arial", 10, "bold"), bg="#ffffff", width=6, anchor="w")
        lbl_stt.pack(side="left")

        mon_var = tk.StringVar(value=list(MENU_QUAN.keys())[0])
        cb_mon = ttk.Combobox(hang_1, textvariable=mon_var, values=list(MENU_QUAN.keys()), state="readonly", width=25)
        cb_mon.pack(side="left", padx=5)
        cb_mon.bind("<<ComboboxSelected>>", cap_nhat_tien)

        size_var = tk.StringVar(value="M")
        rb_m = tk.Radiobutton(hang_1, text="M", value="M", variable=size_var, bg="#ffffff", command=cap_nhat_tien)
        rb_m.pack(side="left", padx=2)
        rb_l = tk.Radiobutton(hang_1, text="L (+5k)", value="L", variable=size_var, bg="#ffffff", command=cap_nhat_tien)
        rb_l.pack(side="left", padx=2)

        lbl_gia = tk.Label(hang_1, text="", font=("Arial", 10, "bold"), fg="#d9534f", bg="#ffffff", width=12, anchor="e")
        lbl_gia.pack(side="right", padx=5)

        btn_xoa = tk.Button(hang_1, text="✕", font=("Arial", 9, "bold"), bg="#ffcdd2", fg="#c62828", bd=0, padx=6, command=lambda: xoa_coc(coc_info))
        btn_xoa.pack(side="right", padx=3)

        # Hàng 2: Chọn Đường và Đá
        hang_2 = tk.Frame(khung_mot_coc, bg="#ffffff")
        hang_2.pack(fill="x", padx=10, pady=2)

        tk.Label(hang_2, text="Tùy chọn:", font=("Arial", 9, "italic"), bg="#ffffff", fg="#666666").pack(side="left", padx=(0, 5))

        duong_var = tk.StringVar(value=MUC_DUONG[0])
        cb_duong = ttk.Combobox(hang_2, textvariable=duong_var, values=MUC_DUONG, state="readonly", width=12, font=("Arial", 9))
        cb_duong.pack(side="left", padx=5)

        da_var = tk.StringVar(value=MUC_DA[0])
        cb_da = ttk.Combobox(hang_2, textvariable=da_var, values=MUC_DA, state="readonly", width=12, font=("Arial", 9))
        cb_da.pack(side="left", padx=5)

        # Hàng 3: Topping
        hang_3 = tk.Frame(khung_mot_coc, bg="#ffffff")
        hang_3.pack(fill="x", padx=10, pady=2)

        tk.Label(hang_3, text="Topping:", font=("Arial", 9, "italic"), bg="#ffffff", fg="#666666").pack(side="left", padx=(0, 5))

        danh_sach_bien_topping = []
        danh_sach_chk_topping = []
        for ten_top, gia_top in TOPPING_QUAN:
            var_top = tk.BooleanVar(value=False)
            chk = tk.Checkbutton(hang_3, text=f"{ten_top} (+{gia_top//1000}k)", variable=var_top, bg="#ffffff", font=("Arial", 9), command=cap_nhat_tien)
            chk.pack(side="left", padx=3)
            danh_sach_bien_topping.append((var_top, gia_top))
            danh_sach_chk_topping.append(chk)

        # Lưu trữ đầy đủ widget để điều khiển trạng thái disabled
        coc_info = {
            "khung": khung_mot_coc,
            "lbl_stt": lbl_stt,
            "mon_var": mon_var,
            "cb_mon": cb_mon,
            "size_var": size_var,
            "rb_m": rb_m,
            "rb_l": rb_l,
            "duong_var": duong_var,
            "cb_duong": cb_duong,
            "da_var": da_var,
            "cb_da": cb_da,
            "danh_sach_bien_topping": danh_sach_bien_topping,
            "danh_sach_chk_topping": danh_sach_chk_topping,
            "lbl_gia": lbl_gia,
            "btn_xoa": btn_xoa,
        }
        danh_sach_coc.append(coc_info)
        cap_nhat_tien()

    btn_them = tk.Button(khung_them, text="+ Thêm cốc", font=("Arial", 10, "bold"), bg="#4CAF50", fg="white", command=them_coc)
    btn_them.pack(side="right")

    # ==========================================
    # 5. CƠ CHẾ KHÓA ĐƠN KHI ĐÃ THANH TOÁN
    # ==========================================
    def khoa_toan_bo_don():
        # Vô hiệu hóa toàn bộ tùy chọn trên từng cốc
        for coc in danh_sach_coc:
            coc["btn_xoa"].config(state="disabled")
            coc["cb_mon"].config(state="disabled")
            coc["rb_m"].config(state="disabled")
            coc["rb_l"].config(state="disabled")
            coc["cb_duong"].config(state="disabled")
            coc["cb_da"].config(state="disabled")
            for chk in coc["danh_sach_chk_topping"]:
                chk.config(state="disabled")

        # Khóa các nút chức năng trên màn hình
        btn_them.config(state="disabled")
        btn_quay_lai.config(state="disabled")
        tt_btn.config(state="disabled")
        for rb in danh_sach_rb_phuong_thuc:
            rb.config(state="disabled")

        # Nút duy nhất còn bấm được là nút tạo đơn mới
        btn_lam_moi.config(state="normal")

    # ==========================================
    # 6. XUẤT FILE & CỬA SỔ HÓA ĐƠN CHI TIẾT
    # ==========================================
    def xuat_file_txt(thoi_gian, noi_dung_chi_tiet):
        ten_file = f"hoadon_ban_{thong_tin_khach['ban']}.txt"
        with open(ten_file, "w", encoding="utf-8") as f:
            f.write("=========================================\n")
            f.write("           TAI BUI RESTAURANT            \n")
            f.write("=========================================\n")
            f.write(f"Thời gian : {thoi_gian}\n")
            f.write(f"Khách hàng: {thong_tin_khach['ten']}\n")
            f.write(f"Bàn số    : {thong_tin_khach['ban']}\n")
            f.write(f"Hình thức : {phuong_thuc_var.get()}\n")
            f.write("-----------------------------------------\n")
            f.write("CHI TIẾT MÓN:\n")
            for item in noi_dung_chi_tiet:
                f.write(f"{item['stt']}. {item['ten']} (Size {item['size']}) - {item['gia']}\n")
                f.write(f"   + {item['duong']} | {item['da']}\n")
                if item['topping']:
                    f.write(f"   + Topping: {', '.join(item['topping'])}\n")
            f.write("-----------------------------------------\n")
            f.write(f"TỔNG CỘNG : {tien_thanh_toan_cuoi[0]:,} VNĐ\n")
            f.write("=========================================\n")
            f.write("     CẢM ƠN QUÝ KHÁCH VÀ HẸN GẶP LẠI!    \n")

    def mo_cua_so_in_bill():
        thoi_gian = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        chi_tiet_bill = []
        for idx, coc in enumerate(danh_sach_coc):
            top_list = [ten for (bien, gia), (ten, g) in zip(coc["danh_sach_bien_topping"], TOPPING_QUAN) if bien.get()]
            chi_tiet_bill.append({
                "stt": idx + 1,
                "ten": coc["mon_var"].get(),
                "size": coc["size_var"].get(),
                "duong": coc["duong_var"].get(),
                "da": coc["da_var"].get(),
                "topping": top_list,
                "gia": coc["lbl_gia"].cget("text")
            })

        xuat_file_txt(thoi_gian, chi_tiet_bill)

        pop = tk.Toplevel(parent)
        pop.title("HÓA ĐƠN THANH TOÁN")
        pop.geometry("480x580")
        pop.configure(bg="#ffffff")
        pop.grab_set()

        tk.Label(pop, text="PHIẾU THANH TOÁN", font=("Arial", 14, "bold"), bg="#ffffff", fg="#2e7d32").pack(pady=(15, 5))
        tk.Label(pop, text="TAI BUI RESTAURANT", font=("Arial", 11, "italic"), bg="#ffffff").pack()

        thong_tin_str = f"Thời gian: {thoi_gian}\nKhách hàng: {thong_tin_khach['ten']}  |  Bàn số: {thong_tin_khach['ban']}\nThanh toán qua: {phuong_thuc_var.get()}"
        tk.Label(pop, text=thong_tin_str, font=("Arial", 10), bg="#ffffff", justify="left").pack(anchor="w", padx=20, pady=10)

        khung_bill = tk.Frame(pop, bg="#f9f9f9", bd=1, relief="groove")
        khung_bill.pack(fill="both", expand=True, padx=20, pady=5)

        txt_bill = tk.Text(khung_bill, font=("Courier New", 10), bg="#f9f9f9", bd=0, padx=10, pady=10)
        txt_bill.pack(fill="both", expand=True)

        for item in chi_tiet_bill:
            txt_bill.insert(tk.END, f"{item['stt']}. {item['ten']} (Size {item['size']}) -> {item['gia']}\n")
            txt_bill.insert(tk.END, f"   [{item['duong']}, {item['da']}]\n")
            if item['topping']:
                txt_bill.insert(tk.END, f"   + Top: {', '.join(item['topping'])}\n")
            txt_bill.insert(tk.END, "-------------------------------------------\n")

        txt_bill.insert(tk.END, f"TỔNG CỘNG: {tien_thanh_toan_cuoi[0]:,} VNĐ\n")
        txt_bill.config(state="disabled")

        tk.Label(pop, text=f"* Đã xuất hóa đơn ra file: hoadon_ban_{thong_tin_khach['ban']}.txt", font=("Arial", 9, "italic"), bg="#ffffff", fg="#00796b").pack(pady=5)

        # Đóng hóa đơn nhưng không tự động reset ngay, để người dùng vẫn xem lại được màn hình đã bị khóa
        tk.Button(pop, text="Đóng phiếu", font=("Arial", 11, "bold"), bg="#4CAF50", fg="white", padx=15, pady=5, command=pop.destroy).pack(pady=(5, 15))

    def thanh_toan():
        ten = thong_tin_khach["ten"]
        ban = thong_tin_khach["ban"]
        xac_nhan = messagebox.askyesno(
            "Xác nhận đơn", 
            f"Khách: {ten} (Bàn {ban})\nPhương thức: {phuong_thuc_var.get()}\nTổng thanh toán: {tien_thanh_toan_cuoi[0]:,} VNĐ\n\nXác nhận thanh toán và in bill?"
        )
        if xac_nhan:
            khoa_toan_bo_don()  # Khóa toàn bộ đơn cũ
            mo_cua_so_in_bill()

    tt_btn = tk.Button(khung_bill_bottom, text="THANH TOÁN VÀ IN BILL", font=("Arial", 12, "bold"), bg="#1fc45b", fg="white", padx=10, pady=5, command=thanh_toan)
    tt_btn.pack(side="left")

    # ==========================================
    # 7. HÀM RESET TẠO ĐƠN MỚI
    # ==========================================
    def reset_toan_bo_don():
        # Xóa toàn bộ cốc cũ
        for coc in danh_sach_coc:
            coc["khung"].destroy()
        danh_sach_coc.clear()

        # Mở khóa lại tất cả các nút
        btn_them.config(state="normal")
        btn_quay_lai.config(state="normal")
        tt_btn.config(state="normal")
        for rb in danh_sach_rb_phuong_thuc:
            rb.config(state="normal")
        them_coc()

    def cap_nhat_khach_hang(ten, ban):
        thong_tin_khach["ten"] = ten
        thong_tin_khach["ban"] = ban
        lbl_chao_mung.config(text=f"Xin chào {ten}! Bạn đang ngồi tại Bàn số {ban}\nVui lòng chọn món và yêu cầu bên dưới:")
        if not danh_sach_coc:
            them_coc()

    return trang, cap_nhat_khach_hang
