import math

def display_logistics(flights):
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for idx, f in enumerate(flights, 1):
        water_barrels = math.ceil(f["passengers"] / 10)
        print(f"{idx}. Mã: {f['flight_id']} | Khởi hành: {f['depart_time']} | Số khách: {f['passengers']:<3} | Dự phòng: {water_barrels} thùng nước.")