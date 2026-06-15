import re

class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id: str, name: str):
        self.card_id = card_id.strip().upper()
        self.name = name.strip().title()  
        
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self) -> int:
        return self.__points

    @property
    def tier(self) -> str:
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id: str) -> bool:
        pattern = r"^RC\d{2}$"
        return bool(re.match(pattern, card_id))

    @classmethod
    def update_point_value(cls, new_value: int) -> bool:
        if new_value > 0:
            cls.point_value_vnd = new_value
            return True
        return False

    def earn_points(self, bill_amount: float) -> int:
        if bill_amount <= 0:
            return 0
        
        points_earned = int(bill_amount // 10000)
        self.__points += points_earned
        
        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"
            print(f"Chúc mừng! Khách hàng {self.name} đã được nâng hạng lên VIP")
            
        return points_earned

    def redeem_points(self, points_to_use: int):
        if points_to_use <= 0 or points_to_use > self.__points:
            return False, 0.0
        
        self.__points -= points_to_use
        
        discount_vnd = points_to_use * MemberCard.point_value_vnd
        return True, discount_vnd


def find_card_by_id(card_id: str, database: list[MemberCard]):
    cleaned_id = card_id.strip().upper()
    for card in database:
        if card.card_id == cleaned_id:
            return card
    return None


def run_pos_system():
    cards_database = [
        MemberCard("RC01", "Nguyen Van A"),
        MemberCard("RC02", "Tran Thi B")
    ]
    cards_database[0].earn_points(1500000)  
    cards_database[1].earn_points(200000)   

    while True:
        print("===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
        print("1. Xem danh sách thẻ thành viên")
        print("2. Đăng ký thẻ mới")
        print("3. Khách mua hàng (Tích điểm)")
        print("4. Khách dùng điểm (Đổi ưu đãi)")
        print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
        print("6. Thoát chương trình")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("----- DANH SÁCH THẺ THÀNH VIÊN -----")
            if not cards_database:
                print("Hệ thống chưa có thẻ thành viên nào.")
                continue
            for index, card in enumerate(cards_database, start=1):

                print(f"{index}. Mã: {card.card_id} | Tên: {card.name:<20} | Điểm: {card.points:<4} | Hạng: {card.tier}")

        elif choice == "2":
            print("--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
            card_id_input = input("Nhập mã thẻ: ").strip()

            if not MemberCard.is_valid_card_id(card_id_input):
                print("Định dạng mã thẻ không hợp lệ")
                continue
            
            if find_card_by_id(card_id_input, cards_database) is not None:
                print("Mã thẻ đã tồn tại trong hệ thống!Vui lòng kiểm tra lại.")
                continue
                
            customer_name = input("Nhập tên khách hàng: ").strip()
            if not customer_name:
                print("Tên khách hàng không được để trống")
                continue
                
            new_card = MemberCard(card_id_input, customer_name)
            cards_database.append(new_card)
            
            print("Đăng ký thẻ thành viên thành công!")
            print(f"Mã thẻ: {new_card.card_id} Tên khách hàng: {new_card.name}")
            print(f"Điểm ban đầu: {new_card.points} Hạng thẻ: {new_card.tier}")

        elif choice == "3":
            print("--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
            card_id_input = input("Nhập mã thẻ: ").strip()
            card = find_card_by_id(card_id_input, cards_database)
            
            if not card:
                print("Không tìm thấy mã thẻ này trong hệ thống")
                continue
                
            try:
                bill_amount = float(input("Nhập tổng tiền hóa đơn: ").strip())
                if bill_amount <= 0:
                    print("Số tiền hóa đơn phải lớn hơn 0 VNĐ")
                    continue
            except ValueError:
                print("Vui lòng nhập số tiền hóa đơn hợp lệ (Kiểu số)")
                continue
                
            points_earned = card.earn_points(bill_amount)
            
            print(f"Khách hàng: {card.name}")
            print(f"Hóa đơn: {bill_amount:,} VNĐ")
            print(f"Số điểm được tích: {points_earned}")
            print(f"Tổng điểm hiện tại: {card.points}")
            print(f"Hạng thẻ hiện tại: {card.tier}")

        elif choice == "4":
            print("--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
            print(f"Tỷ giá hiện tại là: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            
            card_id_input = input("Nhập mã thẻ: ").strip()
            card = find_card_by_id(card_id_input, cards_database)
            
            if not card:
                print("Không tìm thấy mã thẻ này trong hệ thống.")
                continue
                
            try:
                points_to_use = int(input("Nhập số điểm muốn sử dụng: ").strip())
            except ValueError:
                print("Số điểm muốn tiêu phải là định dạng số nguyên.")
                continue
       
            is_success, discount_amount = card.redeem_points(points_to_use)
            
            if is_success:
                print(f"Đã trừ {points_to_use} điểm.")
                print(f"Khách hàng được giảm giá {discount_amount:,} VNĐ vào hóa đơn!")
                print(f"Số điểm còn lại: {card.points}")
                print(f"Hạng thẻ hiện tại: {card.tier}")
            else:
                print("Không thể đổi điểm!")
                print("Số điểm muốn sử dụng vượt quá số điểm hiện có hoặc định dạng không hợp lệ")
                print(f"Điểm hiện tại của khách: {card.points}")
                print(f"Số điểm sau giao dịch: {card.points} (Điểm cũ được giữ nguyên)")

        elif choice == "5":
            print("--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
            print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            
            try:
                new_rate = int(input("Nhập tỷ giá mới cho 1 điểm: ").strip())
                if MemberCard.update_point_value(new_rate):
                    print("Cập nhật tỷ giá thành công!")
                    print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
                else:
                    print("Tỷ giá quy đổi mới phải lớn hơn 0 VNĐ.")
            except ValueError:
                print("Tỷ giá mới nhập vào phải là số nguyên.")

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập lại số từ 1 đến 6")

if __name__ == "__main__":
    run_pos_system()    