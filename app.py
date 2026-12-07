import tkinter as tk
from trang_nhap import tao_trang_nhap_ten
from trang_menu import tao_trang_menu

# Khởi tạo cửa sổ chính
app = tk.Tk()
app.state("zoomed")
app.title("Tai Bui Restaurant - Hệ Thống Gọi Món")
app.configure(bg="#fdf2e9")

# --- HÀM ĐIỀU PHỐI CHUYỂN TRANG ---
def chuyen_sang_menu(ten, ban):
    cap_nhat_khach(ten, ban)
    khung_nhap.pack_forget()
    khung_menu.pack(fill="both", expand=True, padx=20, pady=20)

def quay_lai_nhap_ten():
    khung_menu.pack_forget()
    khung_nhap.pack(expand=True, padx=20, pady=20)

def lam_moi_toan_bo():
    entry_ten.delete(0, tk.END)
    entry_ban.delete(0, tk.END)
    khung_menu.pack_forget()
    khung_nhap.pack(expand=True, padx=20, pady=20)

# --- KHỞI TẠO CÁC GIAO DIỆN TỪ MODULE RIÊNG ---
khung_nhap, entry_ten, entry_ban = tao_trang_nhap_ten(
    parent=app, 
    ham_chuyen_trang=chuyen_sang_menu
)

khung_menu, cap_nhat_khach = tao_trang_menu(
    parent=app, 
    ham_quay_lai=quay_lai_nhap_ten, 
    ham_tao_don_moi_chuyen_trang=lam_moi_toan_bo
)

# Hiển thị trang đăng ký ban đầu
khung_nhap.pack(expand=True, padx=20, pady=20)

app.mainloop()