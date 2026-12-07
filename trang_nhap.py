import tkinter as tk
from tkinter import messagebox

def tao_trang_nhap_ten(parent, ham_chuyen_trang):
    frame = tk.Frame(parent, padx=20, pady=20, relief="solid", bd=1, bg="#ffffff")

    tk.Label(frame, text="ĐĂNG KÝ GỌI MÓN", font=("Arial", 14, "bold"), bg="#ffffff", fg="#2e7d32").grid(
        row=0, column=0, columnspan=2, pady=(10, 20)
    )

    # Tên khách hàng
    tk.Label(frame, text="Tên khách hàng:", font=("Arial", 12, "bold"), bg="#ffffff").grid(
        row=1, column=0, padx=10, pady=10, sticky="w"
    )
    name_input = tk.Entry(frame, font=("Arial", 12), width=25)
    name_input.grid(row=1, column=1, padx=10, pady=10)

    # Số bàn
    tk.Label(frame, text="Số bàn:", font=("Arial", 12, "bold"), bg="#ffffff").grid(
        row=2, column=0, padx=10, pady=10, sticky="w"
    )
    number_input = tk.Entry(frame, font=("Arial", 12), width=25)
    number_input.grid(row=2, column=1, padx=10, pady=10)

    def xac_nhan():
        ten = name_input.get().strip()
        ban = number_input.get().strip()
        if not ten:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập tên trước khi tiếp tục!!")
            return
        if not ban:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập số bàn trước khi tiếp tục!!")
            return
        if not ban.isdigit() or int(ban) <= 0:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập số bàn hợp lệ trước khi tiếp tục!!")
            return

        ham_chuyen_trang(ten, ban)

    btn_xac_nhan = tk.Button(
        frame, text="Xác nhận & Vào Menu", font=("Arial", 12, "bold"),
        bg="#0bdfd4", fg="black", padx=15, pady=5, command=xac_nhan
    )
    btn_xac_nhan.grid(row=3, columnspan=2, padx=10, pady=20)

    return frame, name_input, number_input