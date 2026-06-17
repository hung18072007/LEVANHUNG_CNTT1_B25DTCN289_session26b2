""" 
Câu 1: Vòng lặp thể hiện tính Đa hình (Polymorphism) như thế nào?
Vòng lặp thể hiện tính đa hình bằng cách gửi cùng một thông điệp (use_ultimate()) đến các đối tượng thuộc các lớp khác nhau (Mage và Assassin).

Câu 2: Thời điểm văng lỗi ở code cũ và tác hại?
Thời điểm văng lỗi: Game chỉ văng lỗi NotImplementedError vào thời điểm runtime trong trận đấu,
chính xác là lúc vòng lặp duyệt tới đối tượng Assassin và gọi hàm use_ultimate().

Câu 3: Thời điểm văng lỗi khi sử dụng thư viện abc?
Khi sử dụng module abc và decorator @abstractmethod, nếu lớp Assassin không ghi đè hàm use_ultimate(),
lỗi sẽ văng ra ngay vào thời điểm khởi tạo đối tượng (Instance Creation), tức là ngay dòng Assassin() lúc Loading ván đấu.
"""

from abc import ABC, abstractmethod


class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass

class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

if __name__ == "__main__":
    print("--- LOADING TRẬN ĐẤU ---")
    team_heroes = [Mage(), Assassin()]
    print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

    print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
    for hero in team_heroes:
        hero.use_ultimate()