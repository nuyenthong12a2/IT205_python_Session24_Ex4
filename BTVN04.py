class MenuItem:
    # Class Attribute
    service_charge = 0.0

    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name
        self.__base_price = float(base_price)
        self.__is_available = True

    @property
    def base_price(self):
        return self.__base_price

    @base_price.setter
    def base_price(self, new_price):
        if new_price > 0:
            self.__base_price = float(new_price)
            print("Cập nhật giá gốc thành công!")
        else:
            print("Giá đồ uống phải lớn hơn 0!")
            print("Giá cũ được giữ nguyên.")

    @property
    def is_available(self):
        return self.__is_available

    def toggle_availability(self):
        self.__is_available = not self.__is_available

    def calculate_selling_price(self):

        return self.__base_price + (self.__base_price * MenuItem.service_charge)

    @classmethod
    def update_service_charge(cls, new_rate):
        cls.service_charge = float(new_rate)

    @staticmethod
    def is_valid_item_id(item_code):

        if (
            len(item_code) == 4
            and item_code[:2].isalpha()
            and item_code[:2].isupper()
            and item_code[2:].isdigit()
        ):
            return True
        return False


def main():

    menu_db = [
        MenuItem("CF01", "Cà Phê Đen", 30000),
        MenuItem("CF02", "Bạc Xỉu", 45000),
        MenuItem("TE01", "Trà Đào Cam Sả", 50000),
    ]

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
        print("1. Xem thực đơn & Giá niêm yết")
        print("2. Thêm món mới vào menu")
        print("3. Cập nhật trạng thái (Hết hàng/Còn hàng)")
        print("4. Điều chỉnh giá gốc của món")
        print("5. Cập nhật phụ phí dịch vụ toàn hệ thống")
        print("6. Thoát chương trình")
        print("======================================================")

        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("\n--- THỰC ĐƠN RIKKEI COFFEE ---")
            for idx, item in enumerate(menu_db, 1):
                status_str = "Đang bán" if item.is_available else "HẾT HÀNG"
                selling_price = item.calculate_selling_price()
                print(
                    f"{idx}. Mã: {item.item_id} | Tên: {item.item_name:<15} | Trạng thái: {status_str:<9} | Giá niêm yết: {selling_price:,.0f} VNĐ"
                )

        elif choice == "2":
            print("\n--- THÊM MÓN MỚI VÀO MENU ---")
            item_id = input("Nhập mã món: ").strip()

            if not MenuItem.is_valid_item_id(item_id):
                print("\nMã món không hợp lệ!")
                print("Mã món phải gồm 2 chữ cái in hoa và 2 chữ số. Ví dụ: CF01.")
                continue

            is_duplicate = False
            for item in menu_db:
                if item.item_id == item_id:
                    is_duplicate = True
                    break

            if is_duplicate:
                print("\nMã món đã tồn tại trong hệ thống! Vui lòng nhập mã khác.")
                continue

            item_name = input("Nhập tên món: ").strip()
            try:
                base_price = float(input("Nhập giá gốc: ").strip())
                if base_price <= 0:
                    print("Lỗi: Giá tiền phải lớn hơn 0.")
                    continue

                new_item = MenuItem(item_id, item_name, base_price)
                menu_db.append(new_item)
                print("\nThêm món mới thành công!")
            except ValueError:
                print("\nLỗi: Giá trị nhập vào không phải là số!")

        elif choice == "3":
            print("\n--- CẬP NHẬT TRẠNG THÁI MÓN ---")
            item_id = input("Nhập mã món cần cập nhật: ").strip()
            found_item = None
            for item in menu_db:
                if item.item_id == item_id:
                    found_item = item
                    break

            if found_item:
                found_item.toggle_availability()
                status_msg = "ĐANG BÁN" if found_item.is_available else "HẾT HÀNG"
                print(f"\n>> Đã cập nhật {found_item.item_name} thành {status_msg}!")
            else:
                print("\nKhông tìm thấy món có mã này!")

        elif choice == "4":
            print("\n--- ĐIỀU CHỈNH GIÁ GỐC CỦA MÓN ---")
            item_id = input("Nhập mã món cần đổi giá: ").strip()
            found_item = None
            for item in menu_db:
                if item.item_id == item_id:
                    found_item = item
                    break

            if found_item:
                try:
                    new_price = float(input("Nhập giá tiền mới: ").strip())

                    found_item.base_price = new_price
                except ValueError:
                    print("Lỗi: Giá tiền phải là số!")
            else:
                print("Không tìm thấy món có mã này!")

        elif choice == "5":
            print("\n--- CẬP NHẬT PHỤ PHÍ DỊCH VỤ TOÀN HỆ THỐNG ---")
            print(f"Phụ phí hiện tại: {MenuItem.service_charge * 100}%")
            try:
                new_rate = float(
                    input("Nhập phụ phí mới. Ví dụ 0.1 tương ứng 10%: ").strip()
                )

                MenuItem.update_service_charge(new_rate)
                print("Cập nhật phụ phí dịch vụ thành công!")
            except ValueError:
                print("Lỗi: Giá trị không hợp lệ!")

        elif choice == "6":
            print("\nCảm ơn bạn đã sử dụng hệ thống Rikkei Coffee!")
            break

        else:
            print("\nLựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6!")


if __name__ == "__main__":
    main()
