# ==========================
# AMAZON CART MANAGEMENT
# ==========================

cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]


def find_product(product_id):
    for item in cart_items:
        if item["id"] == product_id:
            return item
    return None


while True:
    print("\n" + "=" * 50)
    print("AMAZON CART MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Xem chi tiết giỏ hàng")
    print("2. Thêm sản phẩm mới hoặc tăng số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if choice == "1":
        if len(cart_items) == 0:
            print("Giỏ hàng đang trống.")
        else:
            print("\nDANH SÁCH SẢN PHẨM")
            print("-" * 80)

            total_quantity = 0
            total_amount = 0

            for item in cart_items:
                item_total = item["number"] * item["price"]

                print(
                    f"ID: {item['id']} | "
                    f"Tên: {item['name']} | "
                    f"SL: {item['number']} | "
                    f"Giá: {item['price']} | "
                    f"Thành tiền: {item_total}"
                )

                total_quantity += item["number"]
                total_amount += item_total

            print("-" * 80)
            print("Tổng số lượng:", total_quantity)
            print("Tổng tiền:", total_amount)

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        product_name = input("Nhập tên sản phẩm: ").strip()

        try:
            quantity = int(input("Nhập số lượng: "))
            price = int(input("Nhập đơn giá: "))

            if quantity <= 0 or price < 0:
                print("Số lượng hoặc đơn giá không hợp lệ.")
                continue

        except ValueError:
            print("Số lượng hoặc đơn giá không hợp lệ.")
            continue

        product = find_product(product_id)

        if product:
            product["number"] += quantity
            print("Đã cộng dồn số lượng sản phẩm.")
        else:
            cart_items.append({
                "id": product_id,
                "name": product_name,
                "number": quantity,
                "price": price
            })
            print("Thêm sản phẩm thành công.")

    elif choice == "3":
        product_id = input(
            "Nhập mã sản phẩm cần cập nhật: "
        ).strip().upper()

        product = find_product(product_id)

        if product is None:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")
            continue

        try:
            new_quantity = int(
                input("Nhập số lượng mới: ")
            )

            if new_quantity <= 0:
                print("Số lượng không hợp lệ.")
                continue

        except ValueError:
            print("Số lượng không hợp lệ.")
            continue

        product["number"] = new_quantity
        print("Cập nhật số lượng thành công.")

    elif choice == "4":
        product_id = input(
            "Nhập mã sản phẩm cần xóa: "
        ).strip().upper()

        product = find_product(product_id)

        if product is None:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")
            continue

        cart_items.remove(product)
        print("Xóa sản phẩm thành công.")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")