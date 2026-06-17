class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available

    def get_status(self):
        if self.is_available:
            return "Đang bán"
        return "Ngừng bán"


menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]


def show_menu():
    print("\n--- DANH SÁCH ĐỒ UỐNG ---")
    print(
        f"{'Mã món':<10}| {'Tên món':<20}| "
        f"{'Giá bán':<10}| {'Trạng thái'}"
    )
    print("-" * 55)

    for drink in menu:
        print(
            f"{drink.code:<10}| "
            f"{drink.name:<20}| "
            f"{drink.price:<10}| "
            f"{drink.get_status()}"
        )


def add_drink():
    print("\n--- THÊM ĐỒ UỐNG MỚI ---")

    code = input("Nhập mã món: ")

    for drink in menu:
        if drink.code == code:
            print("Mã món đã tồn tại trong hệ thống!")
            return

    name = input("Nhập tên món: ")

    try:
        price = int(input("Nhập giá bán: "))

        if price <= 0:
            print("Giá bán không hợp lệ!")
            return

    except ValueError:
        print("Giá bán không hợp lệ!")
        return


    new_drink = Drink(code, name, price)
    menu.append(new_drink)

    print(
        f"Thành công: Đã thêm món {name} vào thực đơn!"
    )


def update_status():
    print("\n--- CẬP NHẬT TRẠNG THÁI ---")

    code = input("Nhập mã món cần cập nhật: ")

    for drink in menu:
        if drink.code == code:
            drink.toggle_available()

            print(
                f"\nĐã cập nhật trạng thái món {code}."
            )
            print(
                f"Trạng thái hiện tại: {drink.get_status()}"
            )
            return

    print("Không tìm thấy món có mã này!")


def main():
    while True:
        print(
            """
=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===

1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình

==============================================
"""
        )

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            show_menu()

        elif choice == "2":
            add_drink()

        elif choice == "3":
            update_status()

        elif choice == "4":
            print(
                "\nCảm ơn bạn đã sử dụng hệ thống "
                "quản lý thực đơn Rikkei Coffee!"
            )
            break

        else:
            print("Lựa chọn không hợp lệ!")

main()