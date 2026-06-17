# (1) Phân tích lỗi (Code Review)
# Câu 1. Nếu để points là thuộc tính public thì hậu quả là gì?

# Ví dụ:

# card1.points = -50

# hoặc:

# card1.points = "một trăm"

# sẽ làm:

# Dữ liệu trong hệ thống bị sai.
# Các phép tính cộng, trừ điểm có thể cho kết quả vô nghĩa.
# Nếu gán chuỗi, chương trình có thể phát sinh lỗi:
# TypeError

# Ví dụ:

# card1.points = "một trăm"
# card1.add_points(50)

# Python sẽ không thể thực hiện:

# "một trăm" + 50

# và hệ thống có thể bị crash. Con người vốn có tài biến một biến số thành thơ ca hoặc số âm chỉ bằng vài cú gõ nhầm đầy cảm hứng.

# Câu 2. Muốn kiểm tra dữ liệu trước khi cho phép gán giá trị mới vào __points thì dùng Decorator nào?

# Dùng:

# @points.setter

# Ví dụ:

# @property
# def points(self):
#     return self.__points

# @points.setter
# def points(self, value):
#     ...

# Setter đóng vai trò như một bộ lọc dữ liệu.

# Câu 3. Tại sao self trong hàm is_eligible_for_voucher() là dư thừa?

# Hàm:

# def is_eligible_for_voucher(self, bill_amount):
#     return bill_amount >= 200000

# không sử dụng:

# self.customer_name
# self.points

# Nó chỉ kiểm tra:

# bill_amount >= 200000

# Do đó việc bắt buộc phải tạo object:

# card1 = MemberCard(...)
# card1.is_eligible_for_voucher(250000)

# là thiết kế không hợp lý.

# Đây chỉ là một hàm tiện ích (utility function), không liên quan tới trạng thái của object.

# Câu 4. Cần dùng Decorator nào?

# Dùng:

# @staticmethod

# Ví dụ:

# @staticmethod
# def is_eligible_for_voucher(bill_amount):
#     return bill_amount >= 200000

# Khi đó có thể gọi:

# MemberCard.is_eligible_for_voucher(250000)
# Khác nhau giữa @staticmethod và @classmethod
# @staticmethod	@classmethod
# Không có self	Không có self
# Không có cls	Có tham số cls
# Không truy cập dữ liệu của object hoặc class	Có thể thao tác với thuộc tính class
# Dùng cho utility function	Dùng để thay đổi dữ liệu chung của class
# (2) Refactoring
# Source code chuẩn OOP
class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    # Getter
    @property
    def points(self):
        return self.__points

    # Setter kiểm tra dữ liệu
    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    # Cộng điểm
    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount
        else:
            print("Số điểm cộng không hợp lệ!")

    # Static Method
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000

card1 = MemberCard("Le Van C", 100)

print("Điểm ban đầu:", card1.points)

# Thu ngân nhập sai
card1.points = -50

print("Điểm sau khi cố gắng sửa:", card1.points)

# Cộng điểm
card1.add_points(30)

print("Điểm hiện tại:", card1.points)

# Kiểm tra voucher trực tiếp từ Class
result = MemberCard.is_eligible_for_voucher(250000)

print("Hóa đơn 250000 có được tặng voucher không?", result)