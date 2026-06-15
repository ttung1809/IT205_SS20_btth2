import logging


DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000},
}

logging.basicConfig(
    filename="highlands.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class ItemNotFoundError(Exception):
    """Raised when drink code does not exist in menu."""


class InvalidQuantityError(Exception):
    """Raised when quantity is less than or equal to zero."""


def display_menu():
    """Display main POS menu."""
    print(" HIGHLANDS MINI POS ".center(50, "="))
    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")
    print("=" * 50)


def view_drink_menu():
    """Display drink menu."""
    print("--- THỰC ĐƠN HIGHLANDS COFFEE ---")

    for code, item in DRINK_MENU.items():
        print(f"[{code}] - {item['name']} - {item['price']:,} VNĐ")


def add_to_order(order, drink_code, quantity):
    """Add a drink item to current order."""
    drink_code = drink_code.strip().upper()

    if drink_code not in DRINK_MENU:
        raise ItemNotFoundError(drink_code)

    if quantity <= 0:
        raise InvalidQuantityError(quantity)

    order.append(
        {
            "code": drink_code,
            "name": DRINK_MENU[drink_code]["name"],
            "price": DRINK_MENU[drink_code]["price"],
            "quantity": quantity,
        }
    )

    logging.info("Added %s of %s to order", quantity, drink_code)


def handle_add_to_order(order):
    """Handle add-to-order feature."""
    print("--- THÊM MÓN VÀO GIỎ ---")

    drink_code = input("Nhập mã đồ uống: ").strip().upper()

    try:
        quantity = int(input("Nhập số lượng: "))
        add_to_order(order, drink_code, quantity)

        drink_name = DRINK_MENU[drink_code]["name"]
        print(f"Đã thêm {quantity} x {drink_name} vào giỏ hàng.")

    except ValueError:
        print("Vui lòng nhập số lượng là một số nguyên!")
        logging.error("ValueError - Invalid quantity input")

    except ItemNotFoundError:
        print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
        logging.warning("ItemNotFoundError - Code: %s", drink_code)

    except InvalidQuantityError:
        print("Số lượng phải lớn hơn 0!")
        logging.warning("InvalidQuantityError - Quantity: %s", quantity)


def calculate_total(order):
    """Calculate total price of current order."""
    total = 0

    for item in order:
        total += item["price"] * item["quantity"]

    return total


def view_order(order):
    """Display current order and total price."""
    if not order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("--- GIỎ HÀNG HIỆN TẠI ---")
    print("Mã SP | Tên đồ uống          | Đơn giá  | Số lượng | Thành tiền")
    print("-" * 64)

    for item in order:
        sub_total = item["price"] * item["quantity"]

        print(
            f"{item['code']:<5} | "
            f"{item['name']:<20} | "
            f"{item['price']:<8,} | "
            f"{item['quantity']:<8} | "
            f"{sub_total:,} VNĐ"
        )

    print("-" * 64)
    print(f"Tổng tiền cần thanh toán: {calculate_total(order):,} VNĐ")


def checkout(order):
    """Checkout current order and clear cart."""
    if not order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("--- THANH TOÁN ---")

    total = calculate_total(order)
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")

    confirm = input(f"Xác nhận thanh toán {total:,} VNĐ? (y/n): ")
    confirm = confirm.strip().lower()

    if confirm == "y":
        print("Thanh toán thành công.")
        logging.info("Checkout successful")
        order.clear()
        print("Giỏ hàng đã được làm trống.")

    elif confirm == "n":
        print("Đã hủy thao tác thanh toán. Quay lại menu chính.")

    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")


def main():
    """Run Highlands Mini POS program."""
    current_order = []

    logging.info("Highlands Mini POS started")

    while True:
        display_menu()

        try:
            choice = int(input("Chọn chức năng (1-5): "))
        except ValueError:
            print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")
            logging.error("ValueError - Invalid menu choice input")
            continue

        match choice:
            case 1:
                logging.info("View drink menu selected")
                view_drink_menu()
            case 2:
                logging.info("Add to order selected")
                handle_add_to_order(current_order)
            case 3:
                logging.info("View order selected")
                view_order(current_order)
            case 4:
                logging.info("Checkout selected")
                checkout(current_order)
            case 5:
                logging.info("Cashier logged out. System shutdown.")
                print("Đã thoát ca làm việc. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
                logging.warning("Invalid menu choice: %s", choice)


if __name__ == "__main__":
    main()