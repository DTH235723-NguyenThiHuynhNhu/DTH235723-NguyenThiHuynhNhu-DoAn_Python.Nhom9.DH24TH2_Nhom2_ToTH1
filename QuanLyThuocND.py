import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry 
import mysql.connector 
from datetime import date, timedelta
from typing import Dict, List, Tuple

# ----------------- HÀM KẾT NỐI DB -----------------
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Nhu15011507@",  
    "database": "QLThuoc"           
}

def connect_db():
    """Thiết lập kết nối đến cơ sở dữ liệu QLThuoc."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except mysql.connector.Error as err:
        messagebox.showerror("Lỗi Kết Nối", f"Không thể kết nối đến MySQL.\nLỗi: {err}")
        return None
import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry


# Hàm căn giữa cửa sổ
def center_window(win, w=850, h=620):
    ws = win.winfo_screenwidth()
    hs = win.winfo_screenheight()
    x = (ws // 2) - (w // 2)
    y = (hs // 2) - (h // 2)
    win.geometry(f"{w}x{h}+{x}+{y}")

# ================== FORM ĐĂNG NHẬP ==================
def open_login_form(root):
    login = tk.Toplevel(root)
    login.title("Đăng nhập")
    login.configure(bg="#b4edf0")
    center_window(login, 850, 620)

    tk.Label(login, text="ĐĂNG NHẬP", font=("Arial", 20, "bold"), bg="#e8f6ff").pack(pady=20)

    tk.Label(login, text="Tên đăng nhập:", bg="#e8f6ff").pack(pady=5)
    user = tk.Entry(login, width=30)
    user.pack()

    tk.Label(login, text="Mật khẩu:", bg="#e8f6ff").pack(pady=5)
    pwd = tk.Entry(login, width=30, show="*")
    pwd.pack()

    def tiep_tuc():
        if user.get() == "" or pwd.get() == "":
            messagebox.showerror("Lỗi", "Vui lòng nhập đầy đủ thông tin!")
        else:
            login.destroy()
            messagebox.showinfo("OK", "Đăng nhập thành công")
            root.deiconify()
            # open_main_form(root)

    tk.Button(login, text="Tiếp tục", width=15, command=tiep_tuc).pack(pady=10)
    tk.Button(login, text="Thoát", width=15, command=login.destroy).pack()

# ================== FORM ĐĂNG KÝ ==================
def open_register_form(root):
    reg = tk.Toplevel(root)
    reg.title("Đăng ký")
    reg.configure(bg="#b4edf0")
    center_window(reg, 850, 620)

    tk.Label(reg, text="ĐĂNG KÝ", font=("Arial", 20, "bold"), bg="#e8f6ff").pack(pady=20)

    tk.Label(reg, text="Tên đăng ký:", bg="#e8f6ff").pack(pady=5)
    user = tk.Entry(reg, width=30)
    user.pack()

    tk.Label(reg, text="Mật khẩu:", bg="#e8f6ff").pack(pady=5)
    pwd = tk.Entry(reg, width=30, show="*")
    pwd.pack()

    tk.Label(reg, text="Xác nhận mật khẩu:", bg="#e8f6ff").pack(pady=5)
    confirm = tk.Entry(reg, width=30, show="*")
    confirm.pack()

    tk.Label(reg, text="Email:", bg="#e8f6ff").pack(pady=5)
    email = tk.Entry(reg, width=30)
    email.pack()

    def tiep_tuc():
        if pwd.get() != confirm.get():
            messagebox.showerror("Sai mật khẩu", "Mật khẩu xác nhận không trùng khớp!")
        elif not user.get() or not email.get():
            messagebox.showerror("Thiếu dữ liệu", "Vui lòng nhập đầy đủ thông tin!")
        else:
            reg.destroy()
            messagebox.showinfo("OK", "Đăng ký thành công")
            root.deiconify()
            # open_main_form(root)

    tk.Button(reg, text="Tiếp tục", width=15, command=tiep_tuc).pack(pady=10)
    tk.Button(reg, text="Thoát", width=15, command=reg.destroy).pack()

# ================== FORM GIỚI THIỆU ==================
def open_intro_form(root):
    intro = tk.Toplevel(root)
    intro.title("Giới thiệu")
    intro.configure(bg="#b4edf0")
    center_window(intro, 850, 620)

    tk.Label(intro, text="ĐIỀU KHOẢN SỬ DỤNG", font=("Arial", 20, "bold"), bg="#f2f7ff").pack(pady=20)

    tk.Label(intro,
             text="• Bạn đồng ý cung cấp thông tin đăng nhập.\n"
                  "• Không chia sẻ tài khoản cho người khác.\n"
                  "• Mọi dữ liệu được bảo mật theo quy định.",
             bg="#f2f7ff", justify="left", font=("Arial", 14)).pack(pady=10)

    agree_var = tk.IntVar()
    tk.Checkbutton(intro, text="Tôi đồng ý với điều khoản", variable=agree_var, bg="#f2f7ff", font=("Arial", 12)).pack(pady=10)

    def go_login():
        if agree_var.get() == 0:
            messagebox.showwarning("Chưa đồng ý", "Bạn phải đồng ý điều khoản!")
            return
        intro.destroy()
        open_login_form(root)

    def go_register():
        if agree_var.get() == 0:
            messagebox.showwarning("Chưa đồng ý", "Bạn phải đồng ý điều khoản!")
            return
        intro.destroy()
        open_register_form(root)

    tk.Button(intro, text="Đăng nhập", width=15, command=go_login).pack(pady=10)
    tk.Button(intro, text="Đăng ký", width=15, command=go_register).pack(pady=10)
    tk.Button(intro, text="Thoát", width=15, command=intro.destroy).pack(pady=10)

# ========== Khởi chạy form giới thiệu ==========
root = tk.Tk()
root.withdraw()  # ẩn cửa sổ gốc
open_intro_form(root)
# ----------------- HÀM TIỆN ÍCH CHO KHÓA NGOẠI -----------------

def get_db_data(table: str, id_col: str, name_col: str) -> Tuple[Dict[str, int], List[str]]:
    """Lấy danh sách Tên và ID từ bảng khóa ngoại."""
    conn = connect_db()
    if not conn: return {}, []
    try:
        cur = conn.cursor()
        cur.execute(f"SELECT {id_col}, {name_col} FROM {table}")
        rows = cur.fetchall()
        data_dict = {row[1]: row[0] for row in rows}
        data_list = [row[1] for row in rows]
        return data_dict, data_list
    except Exception as e:
        print(f"Lỗi lấy dữ liệu từ bảng {table}: {e}")
        return {}, []
    finally:
        if conn and conn.is_connected():
            conn.close()

# Khởi tạo dữ liệu toàn cục (Mapping từ Tên sang ID)
NCC_MAP, NCC_NAMES = get_db_data("nhacungcap", "MaNCC", "TenNCC")
LOAI_MAP, LOAI_NAMES = get_db_data("loaithuoc", "MaLoai", "TenLoai")

def get_id_by_name(name: str, map_dict: Dict[str, int]) -> int | None:
    """Chuyển Tên thành ID (khóa ngoại)."""
    return map_dict.get(name)

# ----------------- CẤU HÌNH GIAO DIỆN -----------------

def center_window(win, w=850, h=620): 
    ws = win.winfo_screenwidth() 
    hs = win.winfo_screenheight() 
    x = (ws // 2) - (w // 2) 
    y = (hs // 2) - (h // 2) 
    win.geometry(f'{w}x{h}+{x}+{y}') 

# ====== Cửa sổ chính ====== 
root.title("Quản lý thuốc nông dược") 
center_window(root, 850, 620) 
root.resizable(False, False) 
root.configure(bg="#b4edf0") 

# ====== Tiêu đề ====== 
lbl_title = tk.Label(root, text="QUẢN LÝ THUỐC NÔNG DƯỢC", font=("Arial", 18, "bold"),bg="#90d6eb", fg="#3664fa")
lbl_title.pack(pady=10) 

# ====== Frame nhập thông tin ====== 
frame_info = tk.Frame(root)
frame_info.pack(padx=(80,80),pady=10, fill="x")


# --- Khai báo Entry và Combobox ---
entry_mathuoc = tk.Entry(frame_info, width=10)
entry_tenthuoc = tk.Entry(frame_info, width=20)
entry_soluong = tk.Entry(frame_info, width=15)
entry_giaban = tk.Entry(frame_info, width=15)
entry_gianhap = tk.Entry(frame_info, width=15)

# Comboboxes cho Khóa ngoại
ncc_var = tk.StringVar()
combo_ncc = ttk.Combobox(frame_info, width=17, textvariable=ncc_var, values=NCC_NAMES, state='readonly')

loai_var = tk.StringVar()
combo_loai = ttk.Combobox(frame_info, width=17, textvariable=loai_var, values=LOAI_NAMES, state='readonly')

# DateEntry
date_nsx = DateEntry(frame_info, width=12, background="darkblue", foreground="white", date_pattern="yyyy-mm-dd")
date_hsd = DateEntry(frame_info, width=12, background="darkblue", foreground="white", date_pattern="yyyy-mm-dd")
date_hsd.set_date(date.today() + timedelta(days=365)) 
date_nsx.set_date(date.today()) 

# --- Row 0 ---
tk.Label(frame_info, text="Mã thuốc").grid(row=0, column=0, padx=5, pady=(0,2), sticky="e")
entry_mathuoc.grid(row=0, column=1, padx=(2,0), pady=5, sticky="ew")

tk.Label(frame_info, text="Tên thuốc").grid(row=0, column=2, padx=(0,2), pady=5, sticky="e")
entry_tenthuoc.grid(row=0, column=3, padx=(2,0), pady=5, sticky="ew")

tk.Label(frame_info, text="Giá bán").grid(row=0, column=4, padx=(0,2), pady=5, sticky="e")
entry_giaban.grid(row=0, column=5, padx=(2,0), pady=5, sticky="ew")


# --- Row 1 ---
tk.Label(frame_info, text="Nhà CC").grid(row=1, column=0, padx=(0,2), pady=5, sticky="e")
combo_ncc.grid(row=1, column=1, padx=(2,0), pady=5, sticky="ew")

tk.Label(frame_info, text="Loại thuốc").grid(row=1, column=2, padx=(0,2), pady=5, sticky="e")
combo_loai.grid(row=1, column=3, padx=(2,0), pady=5, sticky="ew")

tk.Label(frame_info, text="Giá nhập").grid(row=1, column=4, padx=(0,2), pady=7, sticky="e")
entry_gianhap.grid(row=1, column=5, padx=(2,0), pady=7, sticky="ew")


# --- Row 2 ---
tk.Label(frame_info, text="NSX").grid(row=2, column=0, padx=(2,0), pady=5, sticky="e")
date_nsx.grid(row=2, column=1, padx=(0,2), pady=10, sticky="ew")

tk.Label(frame_info, text="HSD").grid(row=2, column=2, padx=(2,0), pady=5, sticky="e")
date_hsd.grid(row=2, column=3, padx=(2,0), pady=5, sticky="ew")

tk.Label(frame_info, text="Số lượng").grid(row=2, column=4, padx=(0,2), pady=5, sticky="e")
entry_soluong.grid(row=2, column=5, padx=(2,0), pady=5, sticky="ew")


# --- Căn đều cột ---
for i in range(6):
    frame_info.grid_columnconfigure(i, weight=1, uniform="col")

# --- Đặt chiều rộng và căn trái nội dung trong ô ---
entry_width = 25
for widget in frame_info.winfo_children():
    # Entry
    if isinstance(widget, tk.Entry):
        widget.config(width=entry_width, justify="left")
    # Combobox
    elif isinstance(widget, ttk.Combobox):
        widget.config(width=entry_width, state="readonly")
    # DateEntry (nếu bạn đang dùng từ tkcalendar)
    elif "DateEntry" in str(type(widget)):
        widget.config(width=entry_width, justify="left")



# ====== Bảng danh sách thuốc nông dược ======
lbl_ds = tk.Label(root, text="Danh sách thuốc nông dược", font=("Arial", 10, "bold"))
lbl_ds.pack(pady=5, anchor="w", padx=10)

# Cột Treeview 
columns = ("ma_thuoc", "ten_thuoc", "ten_loai", "ten_ncc", "gia_ban", "so_luong", "gia_nhap", "ngay_sx", "han_sd")
tree = ttk.Treeview(root, columns=columns, show="headings", height=12)

display_headings = ["Mã thuốc", "Tên thuốc", "Loại", "Nhà CC", "Giá bán", "SL", "Giá nhập", "Ngày SX", "Hạn SD"]
widths = [60, 140, 120, 100, 70, 50, 70, 80, 80]
for i, col in enumerate(columns):
    tree.heading(col, text=display_headings[i])
    tree.column(col, width=widths[i], anchor="center")
    
tree.column("ten_thuoc", anchor="w")
tree.column("ten_loai", anchor="w")
tree.column("ten_ncc", anchor="w")

tree.pack(padx=10, pady=5, fill="both", expand=True)

# ----------------- CÁC HÀM CRUD ĐÃ SỬA CHO KHÓA NGOẠI -----------------

def clear_input():
    """Xóa trắng các trường nhập liệu."""
    entry_mathuoc.delete(0, tk.END)
    entry_tenthuoc.delete(0, tk.END)
    ncc_var.set('')     
    loai_var.set('')    
    entry_giaban.delete(0, tk.END)
    entry_soluong.delete(0, tk.END)
    entry_gianhap.delete(0, tk.END)
    
    entry_mathuoc.config(state=tk.NORMAL)
    date_nsx.set_date(date.today())
    date_hsd.set_date(date.today() + timedelta(days=365))
    
def load_data():
    """Tải dữ liệu từ MySQL lên Treeview (Dùng 2 JOIN)."""
    for i in tree.get_children():
        tree.delete(i)
     
    conn = connect_db()
    if not conn: return
    
    try:
        cur = conn.cursor()
        # Dùng JOIN để lấy Tên Loại và Tên NCC
        cur.execute("""
            SELECT 
                t.ma_thuoc, t.ten_thuoc, lt.TenLoai, ncc.TenNCC, 
                t.gia_ban, t.so_luong, t.gia_nhap, t.ngay_san_xuat, t.han_su_dung
            FROM thuoc t
            JOIN loaithuoc lt ON t.MaLoai = lt.MaLoai
            JOIN nhacungcap ncc ON t.nha_cung_cap = ncc.MaNCC
            ORDER BY t.ma_thuoc
        """) 
        
        for row in cur.fetchall():
            r_list = list(row)
            r_list[7] = str(r_list[7]) if r_list[7] else '' 
            r_list[8] = str(r_list[8]) if r_list[8] else '' 
            tree.insert("", tk.END, values=r_list)
            
    except Exception as e:
        messagebox.showerror("Lỗi DB", f"Lỗi tải dữ liệu: {str(e)}")
    finally:
        if conn and conn.is_connected():
            conn.close()

def them_thuoc():
    """Thêm thuốc mới (chuyển Tên thành ID trước khi INSERT)."""
    mathuoc = entry_mathuoc.get().strip()
    tenthuoc = entry_tenthuoc.get().strip()
    
    # Chuyển Tên thành ID Khóa ngoại
    loai_id = get_id_by_name(loai_var.get(), LOAI_MAP)
    ncc_id = get_id_by_name(ncc_var.get(), NCC_MAP)
    
    if not mathuoc or not tenthuoc or loai_id is None or ncc_id is None: 
        messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập Mã, Tên và chọn Loại, NCC hợp lệ.") 
        return 

    conn = connect_db()
    if not conn: return
    
    try:
        cur = conn.cursor()
        # Dùng MaLoai và nha_cung_cap (ID)
        cur.execute("""
            INSERT INTO thuoc (ma_thuoc, ten_thuoc, MaLoai, nha_cung_cap, gia_ban, so_luong, gia_nhap, ngay_san_xuat, han_su_dung) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (mathuoc, tenthuoc, loai_id, ncc_id, 
              entry_giaban.get() or 0, 
              entry_soluong.get() or 0, 
              entry_gianhap.get() or 0, 
              date_nsx.get_date(), 
              date_hsd.get_date()))
        
        conn.commit()
        load_data()
        clear_input()
        messagebox.showinfo("Thành công", "Đã thêm thuốc mới.")
        
    except mysql.connector.Error as e:
        if e.errno == 1062:
            messagebox.showerror("Lỗi thêm", f"Mã thuốc '{mathuoc}' đã tồn tại.")
        else:
             messagebox.showerror("Lỗi DB", str(e))
    except Exception as e:
        messagebox.showerror("Lỗi", str(e))
    finally:
        if conn and conn.is_connected():
            conn.close()

def xoa_thuoc():
    """Xóa thuốc đã chọn."""
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Chưa chọn", "Hãy chọn thuốc để xóa")
        return
        
    mathuoc = tree.item(selected[0])["values"][0] 
    
    if not messagebox.askyesno("Xác nhận xóa", f"Bạn có chắc muốn xóa thuốc có Mã: {mathuoc}?"):
        return
        
    conn = connect_db()
    if not conn: return
    
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM thuoc WHERE ma_thuoc=%s", (mathuoc,))
        conn.commit()
        load_data()
        clear_input()
        messagebox.showinfo("Thành công", "Đã xóa thuốc.")
    except Exception as e:
        messagebox.showerror("Lỗi", str(e))
    finally:
        if conn and conn.is_connected():
            conn.close()
            
def sua_thuoc(event=None):
    """Điền dữ liệu từ dòng được chọn lên các Entry/Combobox để sửa."""
    selected = tree.selection()
    if not selected: return
        
    values = tree.item(selected[0])["values"]
    
    clear_input()
    
    # Điền lại dữ liệu
    entry_mathuoc.insert(0, values[0])
    entry_tenthuoc.insert(0, values[1])
    loai_var.set(values[2]) # Tên Loại
    ncc_var.set(values[3])  # Tên NCC
    entry_giaban.insert(0, values[4])
    entry_soluong.insert(0, values[5])
    entry_gianhap.insert(0, values[6])
    
    # Thiết lập ngày
    date_nsx.set_date(values[7]) 
    date_hsd.set_date(values[8])
    
    entry_mathuoc.config(state=tk.DISABLED)

tree.bind("<<TreeviewSelect>>", sua_thuoc)

def luu_thuoc():
    """Lưu (cập nhật) thông tin thuốc."""
    current_state = entry_mathuoc.cget("state")
    if current_state == tk.DISABLED: entry_mathuoc.config(state=tk.NORMAL)
    mathuoc = entry_mathuoc.get()
    if current_state == tk.DISABLED: entry_mathuoc.config(state=tk.DISABLED)

    if not mathuoc and current_state != tk.DISABLED:
         messagebox.showwarning("Lỗi", "Vui lòng chọn thuốc để lưu.")
         return
    
    # Chuyển Tên thành ID Khóa ngoại
    loai_id = get_id_by_name(loai_var.get(), LOAI_MAP)
    ncc_id = get_id_by_name(ncc_var.get(), NCC_MAP)
    
    if loai_id is None or ncc_id is None:
        messagebox.showwarning("Thiếu dữ liệu", "Vui lòng chọn Loại thuốc và Nhà cung cấp hợp lệ.") 
        return
        
    conn = connect_db()
    if not conn: return
    
    try:
        cur = conn.cursor()
        # Dùng MaLoai (ID) và nha_cung_cap (ID)
        cur.execute("""
            UPDATE thuoc SET 
                ten_thuoc=%s, MaLoai=%s, nha_cung_cap=%s, gia_ban=%s, so_luong=%s, gia_nhap=%s, 
                ngay_san_xuat=%s, han_su_dung=%s
            WHERE ma_thuoc=%s
        """, (entry_tenthuoc.get(), loai_id, ncc_id, 
              entry_giaban.get() or 0, 
              entry_soluong.get() or 0, 
              entry_gianhap.get() or 0, 
              date_nsx.get_date(), 
              date_hsd.get_date(), 
              mathuoc))
        
        conn.commit()
        load_data()
        clear_input()
        entry_mathuoc.config(state=tk.NORMAL)
        messagebox.showinfo("Thành công", "Đã cập nhật thông tin thuốc.")
    except Exception as e:
        messagebox.showerror("Lỗi", str(e))
    finally:
        if conn and conn.is_connected():
            conn.close()

# ====== Frame nút ======
frame_btn = tk.Frame(root)
frame_btn.pack(pady=10)

tk.Button(frame_btn, text="Thêm", width=8,bg="#20C5F8", command=them_thuoc).grid(row=0, column=0, padx=5)
tk.Button(frame_btn, text="Lưu", width=8,bg="#20C5F8", command=luu_thuoc).grid(row=0, column=1, padx=5)
tk.Button(frame_btn, text="Sửa", width=8,bg="#20C5F8", command=sua_thuoc).grid(row=0, column=2, padx=5)
tk.Button(frame_btn, text="Hủy", width=8,bg="#20C5F8", command=lambda: [clear_input(), entry_mathuoc.config(state=tk.NORMAL)]).grid(row=0, column=3, padx=5)
tk.Button(frame_btn, text="Xóa", width=8,bg="#20C5F8", command=xoa_thuoc).grid(row=0, column=4, padx=5)
tk.Button(frame_btn, text="Thoát", width=8,bg="#20C5F8", command=root.quit).grid(row=0, column=5, padx=5)


# ====== Load dữ liệu ban đầu ======
load_data()
root.mainloop()