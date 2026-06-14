from datetime import datetime

def check_duplicate_id(flight_id, flight_list):
    return any(f["flight_id"] == flight_id.strip().upper() for f in flight_list)

def add_flight(flights):
    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    fid = input("Nhập mã chuyến bay: ").strip().upper()
    if check_duplicate_id(fid, flights):
        print(">> Lỗi: Mã chuyến bay đã tồn tại!")
        return

    try:
        passengers = int(input("Nhập số lượng hành khách: "))
        depart_str = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")
        datetime.strptime(depart_str, "%Y-%m-%d %H:%M:%S")
        duration = int(input("Nhập số phút bay: "))
        
        flights.append({"flight_id": fid, "passengers": passengers, "depart_time": depart_str, "duration_min": duration})
        print(f">> Thêm chuyến bay {fid} thành công!")
    except ValueError:
        print(">> Lỗi: Sai định dạng dữ liệu (Ngày tháng hoặc số)!")