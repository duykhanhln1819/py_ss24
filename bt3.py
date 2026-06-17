# (1) Phân tích thiết kế
# 1. Tại sao point_value_vnd phải là Class Attribute?
# point_value_vnd = 1000

# Đây là quy định dùng chung cho toàn hệ thống.

# Nếu khai báo:

# def __init__(self):
#     self.point_value_vnd = 1000

# thì mỗi thẻ sẽ sở hữu một bản sao riêng.

# Khi ban giám đốc thay đổi:

# 1 điểm = 2000 VNĐ

# ta sẽ phải cập nhật từng object một:

# card1.point_value_vnd = 2000
# card2.point_value_vnd = 2000
# card3.point_value_vnd = 2000
# ...

# Dễ gây sai lệch dữ liệu giữa các khách hàng.

# Đặt thành Class Attribute giúp:

# MemberCard.point_value_vnd

# được chia sẻ bởi mọi đối tượng và chỉ cần cập nhật một lần.

# 2. Tại sao is_valid_card_id() nên dùng @staticmethod?

# Hàm kiểm tra:

# RC01
# RC99

# chỉ làm việc với chuỗi mã thẻ.

# Nó không cần:

# self
# cls

# nên phù hợp với:

# @staticmethod

# Có thể gọi trực tiếp:

# MemberCard.is_valid_card_id("RC01")

# mà không cần tạo ra một object giả. Việc tạo một chiếc thẻ trước rồi mới kiểm tra xem mã thẻ có hợp lệ không cũng giống như xây nhà xong mới đo đất, một cách làm khá giàu tính nghệ thuật nhưng không hiệu quả.

# 3. Encapsulation với __points giải quyết vấn đề gì?

# Ngăn việc thay đổi điểm từ bên ngoài:

# card.points = 1000

# hoặc:

# card.__points = 100000

# Điểm chỉ được phép thay đổi thông qua:

# earn_points()
# redeem_points()

# giúp chống:

# Gian lận điểm.
# Trừ âm điểm.
# Phá hỏng dữ liệu hệ thống.
# (2) Triển khai Code
import re


class MemberCard:
    # Class Attribute
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = "Standard"

    # ================= Property =================

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    # ================= Instance Methods =================

    def earn_points(self, bill_amount):
        earned = bill_amount // 10000
        self.__points += earned

        upgraded = False
        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"
            upgraded = True

        return earned, upgraded

    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            return False, 0

        if points_to_use > self.__points:
            return False, 0

        self.__points -= points_to_use

        discount = points_to_use * MemberCard.point_value_vnd

        return True, discount

    # ================= Class Method =================

    @classmethod
    def update_point_value(cls, new_value):
        if new_value > 0:
            cls.point_value_vnd = new_value

    # ================= Static Method =================

    @staticmethod
    def is_valid_card_id(card_id):
        pattern = r"^RC\d{2}$"
        return bool(re.fullmatch(pattern, card_id))


# ================= Helper =================

cards_database = []


def find_card(card_id):
    for card in cards_database:
        if card.card_id == card_id:
            return card
    return None


# Dữ liệu mẫu
card1 = MemberCard("RC01", "Nguyen Van A")
card1.earn_points(1500000)

card2 = MemberCard("RC02", "Tran Thi B")
card2.earn_points(200000)

cards_database.extend([card1, card2])

# ================= Main =================

while True:
    print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm")
    print("6. Thoát chương trình")
    print("================================================")

    choice = input("Chọn chức năng (1-6): ")

    # ===== Chức năng 1 =====
    if choice == "1":

        if not cards_database:
            print("Danh sách rỗng!")
        else:
            for i, card in enumerate(cards_database, start=1):
                print(
                    f"{i}. Mã: {card.card_id} | "
                    f"Tên: {card.name:<20} | "
                    f"Điểm: {card.points:<3} | "
                    f"Hạng: {card.tier}"
                )

    # ===== Chức năng 2 =====
    elif choice == "2":
        print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")

        card_id = input("Nhập mã thẻ: ").strip()

        if not MemberCard.is_valid_card_id(card_id):
            print("Mã thẻ không hợp lệ!")
            continue

        if find_card(card_id):
            print("Mã thẻ đã tồn tại trong hệ thống!")
            continue

        name = input("Nhập tên khách hàng: ")

        new_card = MemberCard(card_id, name)
        cards_database.append(new_card)

        print("\nĐăng ký thành công!")
        print("Mã thẻ:", new_card.card_id)
        print("Tên:", new_card.name)
        print("Điểm:", new_card.points)
        print("Hạng:", new_card.tier)

    # ===== Chức năng 3 =====
    elif choice == "3":
        print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")

        card_id = input("Nhập mã thẻ: ")

        card = find_card(card_id)

        if card is None:
            print("Không tìm thấy thẻ!")
            continue

        bill = int(input("Nhập tổng tiền hóa đơn: "))

        earned, upgraded = card.earn_points(bill)

        print("\nKhách hàng:", card.name)
        print(f"Hóa đơn: {bill:,} VNĐ")
        print("Điểm được cộng:", earned)
        print("Tổng điểm:", card.points)

        if upgraded:
            print("Chúc mừng! Khách hàng đã được nâng hạng lên VIP.")

        print("Hạng hiện tại:", card.tier)

    # ===== Chức năng 4 =====
    elif choice == "4":
        print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")

        print(
            f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
        )

        card_id = input("Nhập mã thẻ: ")

        card = find_card(card_id)

        if card is None:
            print("Không tìm thấy thẻ!")
            continue

        points_to_use = int(input("Nhập số điểm muốn dùng: "))

        success, discount = card.redeem_points(points_to_use)

        if success:
            print(f"Đã trừ {points_to_use} điểm.")
            print(f"Khách hàng được giảm giá {discount:,} VNĐ")
            print("Số điểm còn lại:", card.points)
            print("Hạng hiện tại:", card.tier)

        else:
            print("Không thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print("Điểm hiện tại của khách:", card.points)

    # ===== Chức năng 5 =====
    elif choice == "5":
        print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")

        print(
            f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
        )

        new_value = int(input("Nhập tỷ giá mới: "))

        MemberCard.update_point_value(new_value)

        print("Cập nhật thành công!")
        print(
            f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
        )

    # ===== Thoát =====
    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break

    else:
        print("Lựa chọn không hợp lệ!")