# (1) Thiết kế lớp MenuItem
# Class Attribute
# service_charge = 0.0
# Dùng chung cho tất cả đồ uống.
# Đại diện cho phụ phí dịch vụ toàn hệ thống.
# Instance Attributes

# Public:

# item_id
# item_name

# Private:

# __base_price
# __is_available
# __base_price: giá gốc của món.
# __is_available: trạng thái bán.
# Mặc định khi tạo object:
# __is_available = True
# Methods
# Constructor
# __init__(self, item_id, item_name, base_price)

# Khởi tạo:

# mã món
# tên món
# giá gốc
# trạng thái mặc định: Đang bán
# Getter / Setter

# Getter:

# @property
# base_price

# @property
# is_available

# Setter:

# @base_price.setter

# Kiểm tra:

# giá > 0

# Nếu không hợp lệ:

# Giá đồ uống phải lớn hơn 0!
# Giá cũ được giữ nguyên.
# Instance Methods
# toggle_availability(self)

# Đảo trạng thái:

# True ↔ False
# calculate_selling_price(self)

# Tính:

# Giá niêm yết =
# giá gốc + giá gốc × service_charge
# Class Method
# @classmethod
# update_service_charge(cls, new_rate)

# Thay đổi:

# service_charge

# cho toàn bộ menu.

# Static Method
# @staticmethod
# is_valid_item_id(item_code)

# Kiểm tra:

# 2 ký tự đầu phải là chữ in hoa
# 2 ký tự cuối là số

# Ví dụ hợp lệ:

# CF01
# TE02
# JU99
# (2) Source Code
class MenuItem:
    service_charge = 0.0

    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name.title()
        self.__base_price = base_price
        self.__is_available = True

    # Getter
    @property
    def base_price(self):
        return self.__base_price

    @property
    def is_available(self):
        return self.__is_available

    # Setter
    @base_price.setter
    def base_price(self, new_price):
        if new_price > 0:
            self.__base_price = new_price
            print("Cập nhật giá gốc thành công!")
        else:
            print("Giá đồ uống phải lớn hơn 0!")
            print("Giá cũ được giữ nguyên.")

    # Instance Method
    def toggle_availability(self):
        self.__is_available = not self.__is_available

    # Instance Method
    def calculate_selling_price(self):
        return int(
            self.__base_price +
            self.__base_price * MenuItem.service_charge
        )

    # Class Method
    @classmethod
    def update_service_charge(cls, new_rate):
        if new_rate >= 0:
            cls.service_charge = new_rate

    # Static Method
    @staticmethod
    def is_valid_item_id(item_code):
        if len(item_code) != 4:
            return False

        if not item_code[:2].isalpha():
            return False

        if not item_code[:2].isupper():
            return False

        if not item_code[2:].isdigit():
            return False

        return True


menu_db = [
    MenuItem("CF01", "Cà Phê Đen", 30000),
    MenuItem("CF02", "Bạc Xỉu", 45000),
    MenuItem("TE01", "Trà Đào Cam Sả", 50000)
]


def find_item(item_id):
    for item in menu_db:
        if item.item_id == item_id:
            return item
    return None


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
    print("1. Xem thực đơn")
    print("2. Thêm món mới")
    print("3. Cập nhật trạng thái")
    print("4. Điều chỉnh giá gốc")
    print("5. Cập nhật phụ phí dịch vụ")
    print("6. Thoát")

    choice = input("Chọn chức năng (1-6): ")

    # Chức năng 1
    if choice == "1":
        print("\n--- THỰC ĐƠN ---")

        for i, item in enumerate(menu_db, start=1):
            status = "Đang bán"

            if not item.is_available:
                status = "Hết hàng"

            print(
                f"{i}. Mã: {item.item_id} | "
                f"Tên: {item.item_name:<20} | "
                f"Trạng thái: {status:<10} | "
                f"Giá niêm yết: {item.calculate_selling_price():,} VNĐ"
            )

    # Chức năng 2
    elif choice == "2":
        print("\n--- THÊM MÓN MỚI ---")

        item_id = input("Nhập mã món: ")

        if not MenuItem.is_valid_item_id(item_id):
            print("Mã món không hợp lệ!")
            continue

        if find_item(item_id):
            print("Mã món đã tồn tại!")
            continue

        item_name = input("Nhập tên món: ")
        base_price = int(input("Nhập giá gốc: "))

        if base_price <= 0:
            print("Giá đồ uống phải lớn hơn 0!")
            continue

        menu_db.append(
            MenuItem(item_id, item_name, base_price)
        )

        print("Thêm món mới thành công!")

    # Chức năng 3
    elif choice == "3":
        print("\n--- CẬP NHẬT TRẠNG THÁI ---")

        item_id = input("Nhập mã món: ")

        item = find_item(item_id)

        if item is None:
            print("Không tìm thấy món!")
            continue

        item.toggle_availability()

        if item.is_available:
            print(f">> Đã cập nhật {item.item_name} thành ĐANG BÁN!")
        else:
            print(f">> Đã cập nhật {item.item_name} thành HẾT HÀNG!")

    # Chức năng 4
    elif choice == "4":
        print("\n--- ĐIỀU CHỈNH GIÁ ---")

        item_id = input("Nhập mã món: ")

        item = find_item(item_id)

        if item is None:
            print("Không tìm thấy món!")
            continue

        new_price = int(input("Nhập giá mới: "))

        item.base_price = new_price

    # Chức năng 5
    elif choice == "5":
        print("\n--- CẬP NHẬT PHỤ PHÍ ---")

        print(
            f"Phụ phí hiện tại: {MenuItem.service_charge * 100:.0f}%"
        )

        new_rate = float(
            input("Nhập phụ phí mới (vd 0.1): ")
        )

        MenuItem.update_service_charge(new_rate)

        print("Cập nhật phụ phí dịch vụ thành công!")

    # Chức năng 6
    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break

    else:
        print("Lựa chọn không hợp lệ!")