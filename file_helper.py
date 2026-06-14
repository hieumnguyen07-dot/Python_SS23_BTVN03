import os

def init_storage(dir_name="aviation_logs"):
    if not os.path.exists(dir_name):
        os.mkdir(dir_name)
        print(f"[SYSTEM] Thư mục '{dir_name}' chưa tồn tại. Đang tiến hành khởi tạo...\n[SYSTEM] Tạo thư mục thành công!")
    else:
        print("Thư mục đã tồn tại, bỏ qua bước khởi tạo.")