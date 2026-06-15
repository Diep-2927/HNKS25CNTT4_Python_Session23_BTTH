def clock_in(attendance_book):
    """Chức năng 2: Chấm công vào"""
    emp_id = input("Nhập mã nhân viên: ").strip()
    
    for emp in attendance_book:
        if emp["id"] == emp_id:
            print("Lỗi: Mã nhân viên này đã có hồ sơ chấm công trong ngày!")
            return 

    name = input("Nhập tên nhân viên: ").strip()
    time_in = input("Nhập giờ vào (HH:MM): ").strip()
    
    new_record = {
        "id": emp_id, 
        "name": name, 
        "times": (time_in, None)
    }
    attendance_book.append(new_record)
    print(f"Thành công: Đã ghi nhận {emp_id} chấm công vào lúc {time_in}!")

def clock_out(attendance_book):
    """Chức năng 3: Chấm công ra (Ghi đè Tuple)"""
    emp_id = input("Nhập mã nhân viên: ").strip()
    
    for emp in attendance_book:
        if emp["id"] == emp_id:
            old_in, old_out = emp["times"]
            
            if old_out is not None:
                print(f"Lỗi: Nhân viên {emp_id} đã chấm công ra rồi!")
                return
            
            time_out = input("Nhập giờ ra (HH:MM): ").strip()
            
            emp["times"] = (old_in, time_out)
            
            print(f"Thành công: Đã ghi nhận {emp_id} chấm công ra lúc {time_out}!")
            return
            
    print("Lỗi: Không tìm thấy mã nhân viên trong hệ thống!")