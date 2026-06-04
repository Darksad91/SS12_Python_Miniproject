# ==============================
# SMART PARKING MANAGEMENT SYSTEM
# ==============================

parking_lot = []
next_id = 1

while True:
    print("\n" + "=" * 60)
    print("       QUẢN LÝ BÃI XE - SMART PARKING")
    print("=" * 60)
    print("1. Check-in (Đăng ký xe vào)")
    print("2. Báo cáo tồn kho (Hiển thị danh sách)")
    print("3. Tìm kiếm xe (Theo biển số)")
    print("4. Check-out (Xử lý xe ra & Tính phí)")
    print("5. Thoát chương trình")
    print("=" * 60)

    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()

    # ==========================
    # CHỨC NĂNG 1: CHECK-IN
    # ==========================
    if choice == "1":
        plate = input("Nhập biển số xe: ").strip().upper()

        if plate == "":
            print("ERR-06: Dữ liệu không được để trống!")
            continue

        is_exist = False

        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                is_exist = True
                break

        if is_exist:
            print("ERR-02: Biển số đã tồn tại trong hệ thống!")
            continue

        while True:
            try:
                vehicle_type = int(
                    input("Loại xe (1-Xe máy | 2-Ô tô): ")
                )

                if vehicle_type == 1:
                    vehicle_type = "Xe máy"
                    break
                elif vehicle_type == 2:
                    vehicle_type = "Ô tô"
                    break
                else:
                    print("ERR-03: Loại xe không hợp lệ!")

            except ValueError:
                print("ERR-03: Loại xe không hợp lệ!")

        while True:
            try:
                entry_time = int(
                    input("Nhập giờ vào (0-23): ")
                )

                if 0 <= entry_time <= 23:
                    break

                print("ERR-06: Dữ liệu không hợp lệ!")

            except ValueError:
                print("ERR-06: Dữ liệu không hợp lệ!")

        parking_lot.append({
            "id": next_id,
            "plate": plate,
            "type": vehicle_type,
            "entry_time": entry_time
        })

        next_id += 1

        print("Check-in thành công!")

    # ==========================
    # CHỨC NĂNG 2: DANH SÁCH XE
    # ==========================
    elif choice == "2":

        if len(parking_lot) == 0:
            print("ERR-01: Bãi xe hiện đang trống!")
            continue

        print("\n" + "-" * 70)
        print(
            f"{'ID':<8}"
            f"{'BIỂN SỐ':<20}"
            f"{'LOẠI XE':<15}"
            f"{'GIỜ VÀO':<10}"
        )
        print("-" * 70)

        for vehicle in parking_lot:
            print(
                f"{vehicle['id']:<8}"
                f"{vehicle['plate']:<20}"
                f"{vehicle['type']:<15}"
                f"{vehicle['entry_time']:<10}"
            )

    # ==========================
    # CHỨC NĂNG 3: TÌM KIẾM XE
    # ==========================
    elif choice == "3":

        plate = input(
            "Nhập biển số cần tìm: "
        ).strip().upper()

        found_vehicle = None

        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                found_vehicle = vehicle
                break

        if found_vehicle:
            print("\nThông tin xe:")
            print(found_vehicle)
        else:
            print("ERR-04: Không tìm thấy xe trong bãi!")

    # ==========================
    # CHỨC NĂNG 4: CHECK-OUT
    # ==========================
    elif choice == "4":

        plate = input(
            "Nhập biển số xe cần check-out: "
        ).strip().upper()

        found_vehicle = None

        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                found_vehicle = vehicle
                break

        if found_vehicle is None:
            print("ERR-04: Không tìm thấy xe trong bãi!")
            continue

        while True:
            try:
                exit_time = int(
                    input("Nhập giờ ra (0-23): ")
                )

                if exit_time < found_vehicle["entry_time"]:
                    print("ERR-05: Giờ ra không hợp lệ!")
                    continue

                break

            except ValueError:
                print("ERR-05: Giờ ra không hợp lệ!")

        parking_hours = (
            exit_time - found_vehicle["entry_time"]
        )

        if parking_hours == 0:
            parking_hours = 1

        if found_vehicle["type"] == "Xe máy":
            fee = parking_hours * 5000
        else:
            fee = parking_hours * 10000

        print("\n===== HÓA ĐƠN THANH TOÁN =====")
        print("Biển số:", found_vehicle["plate"])
        print("Loại xe:", found_vehicle["type"])
        print("Giờ vào:", found_vehicle["entry_time"])
        print("Giờ ra:", exit_time)
        print("Số giờ gửi:", parking_hours)
        print("Phí gửi xe:", f"{fee:,} VNĐ")

        parking_lot.remove(found_vehicle)

        print("Check-out thành công!")

    # ==========================
    # CHỨC NĂNG 5: THOÁT
    # ==========================
    elif choice == "5":
        print("Thoát chương trình...")
        break

    # ==========================
    # MENU KHÔNG HỢP LỆ
    # ==========================
    else:
        print("ERR-07: Lựa chọn không hợp lệ!")