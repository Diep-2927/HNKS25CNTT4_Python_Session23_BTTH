from tabulate import tabulate

def display_records(attendance_book):
    table_data = []
    for record in attendance_book:
        c_in, c_out = record["times"]
        c_out_display = c_out if c_out is not None else "[Đang làm việc]"
        
        table_data.append([record["id"], record["name"], c_in, c_out_display])
    
    headers = ["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"]
    print("\n--- BẢNG CHẤM CÔNG ---")
    print(tabulate(table_data, headers=headers, tablefmt="pipe"))