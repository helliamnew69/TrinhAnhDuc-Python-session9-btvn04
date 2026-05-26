# Danh sách đơn hàng ban đầu
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

# Vòng lặp menu chính
while True:

    # Hiển thị menu chính
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    # Nhập lựa chọn
    choice = input("Nhập lựa chọn của bạn: ").strip()

    # Validate menu chính
    if choice not in ["1", "2", "3", "4"]:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    match choice:

        # Chức năng 1: Hiển thị danh sách
        case "1":

            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")

            else:
                print("\nDanh sách đơn hàng hiện tại:")

                for i in range(len(order_list)):
                    print(i + 1, ".", order_list[i])

        # Chức năng 2: Cập nhật danh sách
        case "2":

            while True:

                # Menu cập nhật
                print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
                print("1. Thêm đơn hàng mới")
                print("2. Sửa đơn hàng theo vị trí")
                print("3. Xóa đơn hàng theo vị trí")
                print("4. Quay lại menu chính")

                update_choice = input("Nhập lựa chọn: ").strip()

                # Validate menu con
                if update_choice not in ["1", "2", "3", "4"]:
                    print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                    continue

                match update_choice:

                    # Thêm đơn hàng
                    case "1":

                        order_code = input("Nhập mã đơn hàng: ").strip().upper()
                        status = input("Nhập trạng thái: ").strip().upper()

                        # Validate rỗng
                        if order_code == "" or status == "":
                            print("Mã đơn hàng và trạng thái không được để trống!")

                        else:
                            new_order = order_code + " - " + status
                            order_list.append(new_order)

                            print("Đã thêm đơn hàng:", new_order)

                    # Sửa đơn hàng
                    case "2":

                        try:
                            position = int(input("Nhập vị trí cần sửa: "))

                            if position >= 1 and position <= len(order_list):

                                order_code = input("Nhập mã mới: ").strip().upper()
                                status = input("Nhập trạng thái mới: ").strip().upper()

                                if order_code == "" or status == "":
                                    print("Mã đơn hàng và trạng thái không được để trống!")

                                else:
                                    order_list[position - 1] = order_code + " - " + status
                                    print("Cập nhật thành công!")

                            else:
                                print("Không tồn tại đơn hàng ở vị trí này!")

                        except:
                            print("Vị trí không hợp lệ!")

                    # Xóa đơn hàng
                    case "3":

                        try:
                            position = int(input("Nhập vị trí cần xóa: "))

                            if position >= 1 and position <= len(order_list):

                                deleted_order = order_list.pop(position - 1)

                                print("Đã xóa:", deleted_order)

                            else:
                                print("Không tồn tại đơn hàng ở vị trí này!")

                        except:
                            print("Vị trí không hợp lệ!")

                    # Quay lại menu chính
                    case "4":
                        break

        # Chức năng 3: Thống kê trạng thái
        case "3":

            pending = 0
            delivering = 0
            completed = 0
            cancelled = 0

            # Duyệt danh sách
            for order in order_list:

                parts = order.split(" - ")
                status = parts[1]

                if status == "PENDING":
                    pending += 1

                elif status == "DELIVERING":
                    delivering += 1

                elif status == "COMPLETED":
                    completed += 1

                elif status == "CANCELLED":
                    cancelled += 1

            # In báo cáo
            print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
            print("PENDING:", pending)
            print("DELIVERING:", delivering)
            print("COMPLETED:", completed)
            print("CANCELLED:", cancelled)
            print("Tổng số đơn hàng:", len(order_list))

        # Chức năng 4: Thoát
        case "4":

            print("Thoát chương trình")
            break