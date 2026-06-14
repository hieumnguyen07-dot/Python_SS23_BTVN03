from datetime import datetime, timedelta

def calculate_eta(flight_id, flights):
    flight = next((f for f in flights if f["flight_id"] == flight_id.upper()), None)
    if not flight:
        print(">> Lỗi: Không tìm thấy chuyến bay!")
        return
    
    dep_time = datetime.strptime(flight["depart_time"], "%Y-%m-%d %H:%M:%S")
    eta = dep_time + timedelta(minutes=flight["duration_min"])
    print(f"-> Chuyến bay {flight['flight_id']} cất cánh lúc: {flight['depart_time']}")
    print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}")