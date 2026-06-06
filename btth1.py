raw_logs = []
processed_logs = []


def clean_raw_logs():
    global raw_logs
    print("--- NẠP DỮ LIỆU LOG ---")
    user_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")

    remove_chars = "!@#$"
    trans_table = str.maketrans("", "", remove_chars)

    cleaned = user_input.translate(trans_table)

    logs = [log.strip() for log in cleaned.split(";") if log.strip()]

    raw_logs.extend(logs)
    print(f"Đã làm sạch và lưu {len(logs)} dòng log vào hệ thống.")


def filter_critical_logs():
    global processed_logs
    print("--- LỌC CẢNH BÁO ---")

    processed_logs = [
        log for log in raw_logs if "error" in log.lower() or "critical" in log.lower()
    ]

    if processed_logs:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print(f"- {log}")
    else:
        print("Không tìm thấy cảnh báo nguy hiểm nào.")


def mask_ip():
    print("--- MÃ HÓA IP ---")

    masked_logs = []

    for log in processed_logs:
        parts = log.split()
        new_parts = []

        for word in parts:
            if "." in word:
                ip_split = word.split(".")
                if len(ip_split) == 4 and all(p.isdigit() for p in ip_split):
                    word = ".".join(ip_split[:2] + ["*", "*"])
            new_parts.append(word)

        masked_logs.append(" ".join(new_parts))

    print("Báo cáo log an toàn:")
    for i, log in enumerate(masked_logs, 1):
        print(f"{i}. {log}")

    return masked_logs


def main():
    while True:
        print("============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")

        choice = input("Chọn chức năng (1-4): ")

        match choice:
            case "1":
                clean_raw_logs()
            case "2":
                filter_critical_logs()
            case "3":
                mask_ip()
            case "4":
                print("Hệ thống đã đóng. Tạm biệt.")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn 1-4.")


main()
