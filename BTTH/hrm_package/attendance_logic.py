from datetime import datetime

def evaluate_flex_time(attendance_book):
    """Chức năng 4: Đánh giá vi phạm giờ giấc"""
    print("\n--- ĐÁNH GIÁ VI PHẠM ---")
    time_format = "%H:%M"
    limit_time_str = "10:00"
    limit_time = datetime.strptime(limit_time_str, time_format)
    
    for emp in attendance_book:
        c_in_str, c_out_str = emp["times"]
        
        if c_out_str is None:
            continue 
            
        c_in = datetime.strptime(c_in_str, time_format)
        c_out = datetime.strptime(c_out_str, time_format)
        
        if c_in > limit_time:
            print(f"{emp['id']} - Vi phạm: Đến muộn quá 90 phút.")
        else:
            worked_hours = (c_out - c_in).total_seconds() / 3600
            
            if worked_hours < 9:
                print(f"{emp['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
            else:
                print(f"{emp['id']} - Hợp lệ: Hoàn thành ca làm việc.")