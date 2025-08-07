import datetime
import time
import os

# Hàm để xóa màn hình console
def clear_screen():
    # Kiểm tra hệ điều hành để sử dụng lệnh xóa phù hợp
    if os.name == 'nt':  # 'nt' là Windows
        os.system('cls')
    else:  # 'posix' là Linux, macOS, Unix
        os.system('clear')

# Vòng lặp vô hạn để cập nhật đồng hồ
def digital_clock():
    while True:
        # Xóa màn hình trước khi in thời gian mới
        clear_screen()

        # Lấy thời gian và ngày tháng hiện tại
        now = datetime.datetime.now()

        # Định dạng chuỗi thời gian và ngày tháng
        time_string = now.strftime("%H:%M:%S")
        date_string = now.strftime("%A, %d %B %Y")  # Định dạng ngày, tháng, năm

        # In thời gian và ngày tháng ra console
        print("Đồng Hồ Kỹ Thuật Số")
        print("--------------------")
        print(f"Thời gian: {time_string}")
        print(f"Ngày: {date_string}")
        print("--------------------")

        # Đợi 1 giây trước khi cập nhật lại
        time.sleep(1)

# Chạy đồng hồ
if __name__ == "__main__":
    try:
        digital_clock()
    except KeyboardInterrupt:
        # Xử lý khi người dùng nhấn Ctrl+C để thoát
        clear_screen()
        print("Đồng hồ đã dừng.")

