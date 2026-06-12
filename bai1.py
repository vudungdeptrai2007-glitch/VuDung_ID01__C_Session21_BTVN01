import logging


def show_devices(devices):
    if not devices:
        print("HỆ THỐNG KHÔNG CÓ THIẾT BỊ NÀO.")
        return

    print("=" * 90)
    print(
        f"{'ID':<10}{'LOCATION':<30}{'OLD INDEX':<15}{'NEW INDEX':<15}{'STATUS':<15}"
    )
    print("=" * 90)

    for device in devices:
        print(
            f"{device['id']:<10}"
            f"{device['location']:<30}"
            f"{device['old_index']:<15}"
            f"{device['new_index']:<15}"
            f"{device['status']:<15}"
        )


def input_non_negative_number(message):
    while True:
        try:
            value = float(input(message))
            if value < 0:
                print("Dữ liệu phải >= 0.")
                continue
            return value
        except ValueError:
            print("Vui lòng nhập số hợp lệ.")


def update_indices(devices):
    device_id = input("Nhập mã thiết bị: ").strip()

    device = None
    for item in devices:
        if item["id"] == device_id:
            device = item
            break

    if device is None:
        print("ERR-E01: Không tìm thấy mã thiết bị.")
        logging.error("ERR-E01 - Device not found")
        return

    old_index = input_non_negative_number("Nhập chỉ số cũ: ")

    while True:
        new_index = input_non_negative_number("Nhập chỉ số mới: ")

        if new_index < old_index:
            print("ERR-E02: Chỉ số mới không được nhỏ hơn chỉ số cũ.")
            continue

        break

    device["old_index"] = old_index
    device["new_index"] = new_index

    print("Cập nhật chỉ số thành công.")
    logging.info(f"Updated indices for {device_id}")


def activate_overload(devices):
    device_id = input("Nhập mã thiết bị: ").strip()

    device = None
    for item in devices:
        if item["id"] == device_id:
            device = item
            break

    if device is None:
        print("ERR-E01: Không tìm thấy mã thiết bị.")
        logging.error("ERR-E01 - Device not found")
        return

    if device["status"] == "Overload":
        print("ERR-E04: Thiết bị đã ở trạng thái Overload.")
        logging.error("ERR-E04 - Already overload")
        return

    consumption = device["new_index"] - device["old_index"]

    if consumption > 5000:
        device["status"] = "Overload"
        logging.warning(
            f"Device {device_id} exceeded consumption threshold and switched to Overload"
        )
        print("Kích hoạt cảnh báo quá tải thành công.")
    else:
        print("Thiết bị chưa vượt ngưỡng 5000 kWh.")


def calculate_energy_financials(devices):
    total_consumption = 0

    for device in devices:
        total_consumption += device["new_index"] - device["old_index"]

    unit_price = 3000
    total_cost = total_consumption * unit_price

    discount_percent = 3 if total_consumption >= 50000 else 0
    final_cost = total_cost * (1 - discount_percent / 100)
    return
    total_consumption, discount_percent, final_cost


def show_financial_report(devices):
    total_consumption, discount_percent, final_cost = (
        calculate_energy_financials(devices)
    )

    print("\n========== BÁO CÁO NĂNG LƯỢNG ==========")
    print(f"Tổng điện tiêu thụ : {total_consumption:,.0f} kWh")
    print(f"Chiết khấu áp dụng : {discount_percent}%")
    print(f"Tổng tiền phải trả : {final_cost:,.0f} VND")


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )

    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal",
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload",
        },
        {
            "id": "M03",
            "location": "Packaging Area",
            "old_index": 5000,
            "new_index": 62000,
            "status": "Normal",
        },
    ]

    while True:
        print("\n========== ENERGY MANAGEMENT ==========")
        print("1. Xem danh sách thiết bị")
        print("2. Cập nhật chỉ số điện")
        print("3. Kích hoạt cảnh báo quá tải")
        print("4. Tính tổng điện và chi phí")
        print("5. Thoát")

        try:
            choice = int(input("Nhập lựa chọn: "))
        except ValueError:
            print("Vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == 1:
            show_devices(devices)

        elif choice == 2:
            update_indices(devices)

        elif choice == 3:
            activate_overload(devices)

        elif choice == 4:
            show_financial_report(devices)

        elif choice == 5:
            print("Cảm ơn bạn đã sử dụng hệ thống.")
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()