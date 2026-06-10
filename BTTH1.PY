# Global variables
raw_logs = []
processed_logs = []

def clean_logs(input_str):
    """Làm sạch dữ liệu log thô"""
    table = str.maketrans("", "", "!@#$")
    cleaned = input_str.translate(table)
    logs = [log.strip() for log in cleaned.split(";") if log.strip() != ""]
    return logs

def filter_high_alerts(raw_logs):
    """Lọc các log có ERROR hoặc CRITICAL"""
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return []
    alerts = [log for log in raw_logs if "error" in log.lower() or "critical" in log.lower()]
    return alerts

def mask_ip(processed_logs):
    """Che giấu địa chỉ IP trong log nguy hiểm"""
    if not processed_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return []
    masked = []
    for log in processed_logs:
        words = log.split()
        new_words = []
        for w in words:
            if "." in w:  # có thể là IP
                parts = w.split(".")
                if len(parts) == 4 and all(p.isdigit() for p in parts[:2]): 
                    w = ".".join(parts[:2] + ["*", "*"])
            new_words.append(w)
        masked.append(" ".join(new_words))
    return masked

def main():
    global raw_logs, processed_logs
    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")
        choice = input("Chọn chức năng (1-4): ")

        if not choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")
            continue

        choice = int(choice)
        if choice == 1:
            print("--- NẠP DỮ LIỆU LOG ---")
            inp = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
            raw_logs = clean_logs(inp)
            print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")
        elif choice == 2:
            print("--- LỌC CẢNH BÁO ---")
            processed_logs = filter_high_alerts(raw_logs)
            if processed_logs:
                print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
                for log in processed_logs:
                    print("-", log)
        elif choice == 3:
            print("--- MÃ HÓA IP ---")
            masked_logs = mask_ip(processed_logs)
            if masked_logs:
                print("Báo cáo log an toàn:")
                for i, log in enumerate(masked_logs, start=1):
                    print(f"{i}. {log}")
        elif choice == 4:
            print("Đóng hệ thống. Cảm ơn đã sử dụng!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")

if __name__ == "__main__":
    main()
