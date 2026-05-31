product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:

    print("===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    try:

        choice = int(input("Nhập lựa chọn: "))

    except ValueError:

        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

        continue

    match choice:

        case 1:

            if len(product_list) == 0:

                print("Danh sách sản phẩm hiện đang trống.")

            else:

                print("Danh sách sản phẩm hiện tại:")

                for i in range(len(product_list)):

                    if product_list[i]["quantity"] == 0:

                        status = "Hết hàng"

                    elif product_list[i]["quantity"] <= 5:

                        status = "Sắp hết hàng"

                    else:

                        status = "Còn hàng"

                    print(
                        f"{i+1}. "
                        f"Mã SP: {product_list[i]['product_id']} | "
                        f"Tên: {product_list[i]['product_name']} | "
                        f"Giá: {product_list[i]['price']} | "
                        f"Tồn kho: {product_list[i]['quantity']} | "
                        f"Đã bán: {product_list[i]['sold']} | "
                        f"Trạng thái: {status}"
                    )

        case 2:

            product_id = input(
                "Nhập mã sản phẩm khách muốn mua: "
            ).strip().upper()

            found = False

            for item in product_list:

                if item["product_id"] == product_id:

                    found = True

                    try:

                        buy_quantity = int(
                            input("Nhập số lượng khách mua: ")
                        )

                        if buy_quantity <= 0:

                            print("Số lượng mua không hợp lệ")

                            break

                    except ValueError:

                        print("Số lượng mua không hợp lệ")

                        break

                    if buy_quantity > item["quantity"]:

                        print("Số lượng mua vượt quá tồn kho")

                        break

                    item["quantity"] -= buy_quantity

                    item["sold"] += buy_quantity

                    total_money = buy_quantity * item["price"]

                    print("Bán sản phẩm thành công")

                    print(
                        f"Khách cần thanh toán: {total_money}"
                    )

                    break

            if not found:

                print("Không tìm thấy mã sản phẩm")

        case 3:

            product_id = input(
                "Nhập mã sản phẩm cần nhập thêm: "
            ).strip().upper()

            found = False

            for item in product_list:

                if item["product_id"] == product_id:

                    found = True

                    try:

                        add_quantity = int(
                            input("Nhập số lượng nhập thêm: ")
                        )

                        if add_quantity <= 0:

                            print("Số lượng nhập không hợp lệ")

                            break

                    except ValueError:

                        print("Số lượng nhập không hợp lệ")

                        break

                    item["quantity"] += add_quantity

                    print("Nhập thêm hàng thành công")

                    print(
                        f"Tồn kho mới: {item['quantity']}"
                    )

                    break

            if not found:

                print("Không tìm thấy mã sản phẩm")

        case 4:

            total_revenue = 0

            print("===== BÁO CÁO DOANH THU =====")

            for item in product_list:

                revenue = item["sold"] * item["price"]

                total_revenue += revenue

                print(
                    f"{item['product_name']} | "
                    f"Đã bán: {item['sold']} | "
                    f"Doanh thu: {revenue}"
                )

            print(
                f"Tổng doanh thu: {total_revenue}"
            )

        case 5:

            print("Thoát chương trình")

            break

        case _:

            print(
                "Lựa chọn không hợp lệ, vui lòng nhập lại!"
            )