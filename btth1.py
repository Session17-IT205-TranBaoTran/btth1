# 1. Phân tích cơ chế maketrans và translate
# str.maketrans("", "", "!@#$"): Hàm này tạo ra một bảng ánh xạ dịch thuật (Translation Table) ở tầng mã máy. Khi truyền các ký tự vào tham số thứ 3, Python hiểu rằng tất cả các ký tự này (!, @, #, $) sẽ được gán giá trị ánh xạ là None (đánh dấu để xóa bỏ).

# str.translate(table): Hàm này nhận bảng ánh xạ phía trên rồi quét qua toàn bộ chuỗi văn bản đầu vào. Những ký tự nào được định nghĩa là None trong bảng sẽ bị loại bỏ ngay lập tức.

# Hiệu năng: Cơ chế này chạy trực tiếp ở tầng biên dịch thấp (C-Level) của Python nên tốc độ xử lý nhanh hơn vượt trội so với việc dùng vòng lặp for để kiểm tra từng ký tự hoặc gọi chuỗi phương thức .replace() liên tiếp nhiều lần.

# 2. Thiết kế cấu trúc các hàm nghiệp vụ
# Hàm clean_raw_logs

# Input: raw_input_string (Chuỗi log thô do người dùng nhập vào).

# Output: List (Danh sách các dòng log đã sạch ký tự đặc biệt và khoảng trắng).

# Hàm filter_critical_logs

# Input: logs_list (Danh sách các log đã làm sạch).

# Output: List (Danh sách mới chỉ chứa các log có "ERROR" hoặc "CRITICAL" được lọc bằng List Comprehension).

# Hàm mask_ip_addresses

# Input: critical_logs (Danh sách các log nguy hiểm).

# Output: List (Danh sách log an toàn đã được che giấu 2 dải IP cuối).


# code đã triển khai:

raw_logs = []
processed_logs = []

def clean_raw_logs(raw_input_string):
    """Loai bo ky tu dac biet va tach chuoi thanh list."""
    trash_table = str.maketrans("", "", "!@#$")
    cleaned_string = raw_input_string.translate(trash_table)
    return [line.strip() for line in cleaned_string.split(";") if line.strip()]

def filter_critical_logs(logs_list):
    """Su dung List Comprehension de loc các log nguy hiem."""
    return [log for log in logs_list if "error" in log.lower() or "critical" in log.lower()]

def mask_ip_addresses(critical_logs):
    """Che giau 2 dai so cuoi cua dia chi IP trong cac dong log."""
    masked_list = []
    for log in critical_logs:
        words = log.split()
        for i in range(len(words)):
            if "." in words[i]:
                ip_parts = words[i].split(".")
                if len(ip_parts) == 4:
                    ip_parts[2] = "*"
                    ip_parts[3] = "*"
                    words[i] = ".".join(ip_parts)
        masked_list.append(" ".join(words))
    return masked_list

def main():
    global raw_logs, processed_logs
    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        if choice == "1":
            print("\n--- NẠP DỮ LIỆU LOG ---")
            user_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
            cleaned_data = clean_raw_logs(user_input)
            raw_logs.extend(cleaned_data)
            print(f"Đã làm sạch và lưu {len(cleaned_data)} dòng log vào hệ thống.")
            
        elif choice == "2":
            print("\n--- LỌC CẢNH BÁO ---")
            if not raw_logs:
                print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
                continue
            processed_logs = filter_critical_logs(raw_logs)
            print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
            for log in processed_logs:
                print(f"- {log}")
                
        elif choice == "3":
            print("\n--- MÃ HÓA IP ---")
            if not raw_logs:
                print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
                continue
            if not processed_logs:
                print("Không có log nguy hiểm nào để xử lý mã hóa mã IP.")
                continue
            secured_logs = mask_ip_addresses(processed_logs)
            print("Báo cáo log an toàn:")
            for idx, log in enumerate(secured_logs, 1):
                print(f"{idx}. {log}")
                
        elif choice == "4":
            print("\nĐang đóng hệ thống...")
            break

main()







