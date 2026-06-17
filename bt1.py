# (1) Phân tích lỗi (Code Review)
# 1. Việc gán trực tiếp
# order_table1.total_amount = 0

# đang vi phạm tính chất cốt lõi nào?

# Vi phạm tính đóng gói (Encapsulation).
# Thuộc tính total_amount là public nên bất kỳ ai cũng có thể sửa trực tiếp từ bên ngoài, kiểu như để két tiền ngoài cửa rồi mong mọi người cư xử tử tế. Lịch sử nhân loại cho thấy đó là một niềm tin hơi lạc quan.
# 2. Để kích hoạt cơ chế Name Mangling trong Python, cần đổi tên total_amount thành gì?

# Đổi thành:

# __total_amount

# Ví dụ:

# self.__total_amount = 0

# Python sẽ tự chuyển thành:

# _CoffeeOrder__total_amount

# giúp hạn chế việc truy cập trực tiếp từ bên ngoài.

# 3. Muốn cho phép chỉ đọc tổng tiền mà không được sửa thì dùng Decorator nào?

# Dùng:

# @property

# # Ví dụ:

# @property
# def total_amount(self):
#     return self.__total_amount

# Người dùng có thể:

# print(order.total_amount)

# nhưng không thể:

# order.total_amount = 0

# vì thuộc tính chỉ có getter.

# 4. Dòng lệnh
# self.vat_rate = new_rate

# thực chất Python đang làm gì?

# vat_rate ban đầu là Class Attribute:

# CoffeeOrder.vat_rate = 0.1

# Nhưng khi viết:

# self.vat_rate = new_rate

# Python sẽ tạo ra một Instance Attribute mới cho riêng đối tượng đó.

# Ví dụ:

# order_table1.vat_rate = 0.08

# sẽ tạo:

# order_table1.__dict__
# {
#     'table_number': 'Bàn 1',
#     'vat_rate': 0.08
# }

# Trong khi:

# CoffeeOrder.vat_rate

# vẫn là:

# 0.1

# Nên:

# Bàn 1 → VAT 8%
# Bàn 2 → VAT 10%

# Hệ thống bị lệch thuế giữa các bàn.

# 5. Để cập nhật VAT cho toàn bộ hệ thống thì cần dùng gì?

# Phải dùng:

# @classmethod

# và thay:

# self

# bằng:

# cls

# Ví dụ:

# @classmethod
# def update_vat_rate(cls, new_rate):
#     cls.vat_rate = new_rate

# Khi đó:

# CoffeeOrder.vat_rate

# được thay đổi và tất cả hóa đơn đều dùng mức thuế mới.

# (2) Refactoring theo chuẩn OOP
# Hệ thống quản lý hóa đơn Rikkei Coffee

class CoffeeOrder:
    # Class Attribute
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    # Chỉ đọc tổng tiền
    @property
    def total_amount(self):
        return self.__total_amount

    # Thêm món
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    # Tính hóa đơn cuối cùng
    def calculate_final_bill(self):
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)

    # Cập nhật VAT cho toàn bộ hệ thống
    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate

# Mở hóa đơn cho 2 bàn
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Khách gọi món
order_table1.add_item(50000)
order_table2.add_item(30000)

print("Tổng tiền ban đầu:")
print(order_table1.total_amount)
print(order_table2.total_amount)


# Nhân viên gian lận cố sửa tiền
try:
    order_table1.total_amount = 0
except AttributeError:
    print("\nKhông thể sửa trực tiếp total_amount!")


# Quản lý giảm VAT xuống 8%
CoffeeOrder.update_vat_rate(0.08)

print("\nVAT sau khi cập nhật:")
print("Bàn 1:", order_table1.vat_rate)
print("Bàn 2:", order_table2.vat_rate)

print("\nTổng thanh toán:")
print(f"Bàn 1: {order_table1.calculate_final_bill()} VNĐ")
print(f"Bàn 2: {order_table2.calculate_final_bill()} VNĐ")