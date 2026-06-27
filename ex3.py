"""
1. Kế thừa (Inheritance)
Champion là lớp trừu tượng (abstract class) kế thừa từ ABC.
Phương thức calculate_skill_damage() được khai báo với @abstractmethod
Nhờ đó, Python sẽ ném TypeError nếu có ai cố khởi tạo trực tiếp Champion(...). Đây là cơ chế đảm bảo tính trừu tượng.
Các lớp con:
Warrior: thêm thuộc tính shield_bonus
Mage: thêm thuộc tính ability_power.
Cả hai lớp con đều dùng super().__init__(...) để tái sử dụng các thuộc tính chung (champion_id, name, base_hp, base_atk), chỉ bổ sung chỉ số riêng.

2. Đa hình (Polymorphism)
calculate_skill_damage() được định nghĩa lại ở từng lớp con với công thức riêng:
Warrior: base_atk × 2 + shield_bonus
Mage: base_atk × ability_power
Nhờ cơ chế đa hình, phương thức get_combat_power() trong lớp cha có thể gọi self.calculate_skill_damage() mà không cần biết đối tượng cụ thể. 
Python sẽ tự động chọn đúng phiên bản.
Khi muốn mở rộng thêm hệ mới (Assassin, Ranger…), chỉ cần tạo lớp con mới và ghi đè calculate_skill_damage(). Không cần chỉnh sửa code hiện có. 
Đây là minh chứng cho nguyên tắc Open/Closed.

3. Nạp chồng toán tử (add / radd)
Khi cộng dồn chiến lực cả đội bằng sum(pool), Python thực hiện:
Code
0 + WAR01 + WAR02 + MAG01
Bước đầu tiên: 0 + WAR01  
Python thử int.__add__(0, WAR01) nhưng thất bại, nên gọi WAR01.__radd__(0)
__radd__ trả về get_combat_power() + 0.
Các bước tiếp theo: khi cộng với số thực, Python gọi __add__ của Champion để trả về tổng chiến lực
"""

from abc import ABC, abstractmethod
class Champion(ABC):
    """
    Lớp trừu tượng làm khuôn mẫu cho tất cả các hệ tướng.
    Không thể khởi tạo trực tiếp — phải kế thừa và triển khai
    calculate_skill_damage().
    """
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int):
        """
        Khởi tạo thuộc tính chung của mọi tướng.

        Args:
            champion_id: Mã định danh tướng (VD: 'WAR01').
            name: Tên tướng.
            base_hp: Lượng máu cơ bản (tự động đặt về 100 nếu <= 0).
            base_atk: Sức tấn công cơ bản (tự động đặt về 100 nếu <= 0).
        """
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self) -> float:
        """
        Tính lượng sát thương kỹ năng.
        Bắt buộc mỗi lớp con phải tự định nghĩa theo đặc thù hệ tộc.
        """
        pass

    def get_combat_power(self) -> float:
        """
        Tính điểm chiến lực tổng hợp.
        Công thức: base_hp + calculate_skill_damage() * 1.5
        """
        return self.base_hp + self.calculate_skill_damage() * 1.5
    def __add__(self, other):
        """
        Nạp chồng toán tử +:
        - Champion + Champion  → tổng chiến lực (float)
        - Champion + int/float → chiến lực của Champion cộng số đó
        Cho phép dùng sum() hoặc vòng lặp cộng dồn từ 0.
        """
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return NotImplemented

    def __radd__(self, other):
        """
        Hỗ trợ phép cộng ngược (0 + Champion) để dùng được với sum().
        """
        if isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return NotImplemented

    def __gt__(self, other) -> bool:
        """
        Nạp chồng toán tử >: so sánh chiến lực giữa 2 tướng.
        """
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()
        return NotImplemented

    def __repr__(self):
        return f"<{self.__class__.__name__} {self.champion_id}: {self.name}>"


class Warrior(Champion):
    """
    Hệ Chiến binh — sát thương kỹ năng tăng theo giáp (shield_bonus).
    Kế thừa từ Champion, ghi đè calculate_skill_damage().
    """

    def __init__(self, champion_id: str, name: str, base_hp: int,
        base_atk: int, shield_bonus: int):
        """
        Args:
            shield_bonus: Lượng giáp cộng thêm (chỉ số riêng của Warrior).
        """
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus if shield_bonus >= 0 else 0
    def calculate_skill_damage(self) -> float:
        """Sát thương kỹ năng Warrior = base_atk * 2 + shield_bonus."""
        return self.base_atk * 2 + self.shield_bonus

    def unique_stat_label(self) -> str:
        return f"Armor: {self.shield_bonus}"

    def class_name(self) -> str:
        return "Warrior"


class Mage(Champion):
    """
    Hệ Pháp sư — sát thương kỹ năng nhân với hệ số phép thuật (ability_power).
    Kế thừa từ Champion, ghi đè calculate_skill_damage().
    """

    def __init__(self, champion_id: str, name: str, base_hp: int,
        base_atk: int, ability_power: float):
        """
        Args:
            ability_power: Hệ số sức mạnh phép thuật (VD: 1.5, 2.0).
        """
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power if ability_power > 0 else 1.0

    def calculate_skill_damage(self) -> float:
        """Sát thương kỹ năng Mage = base_atk * ability_power."""
        return self.base_atk * self.ability_power

    def unique_stat_label(self) -> str:
        return f"Mana: {int(self.ability_power * 100)}"

    def class_name(self) -> str:
        return "Mage"


def find_champion(pool: list, code: str):
    """Tìm tướng theo mã trong champion_pool. Trả về None nếu không tìm thấy."""
    code = code.strip().upper()
    for champ in pool:
        if champ.champion_id.upper() == code:
            return champ
    return None

def input_int(prompt: str, min_val: int = None) -> int:
    """Nhập số nguyên từ bàn phím, bắt lỗi nếu người dùng nhập chữ."""
    while True:
        try:
            value = int(input(prompt))
            if min_val is not None and value < min_val:
                print(f"  Giá trị phải >= {min_val}. Vui lòng nhập lại.")
                continue
            return value
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ.")


def input_float(prompt: str, min_val: float = None) -> float:
    """Nhập số thực từ bàn phím, bắt lỗi nếu người dùng nhập chữ."""
    while True:
        try:
            value = float(input(prompt))
            if min_val is not None and value < min_val:
                print(f"  Giá trị phải >= {min_val}. Vui lòng nhập lại.")
                continue
            return value
        except ValueError:
            print("Vui lòng nhập một số hợp lệ.")

def show_champion_pool(pool: list):
    """
    Chức năng 1: Hiển thị toàn bộ bể tướng dạng bảng.
    """
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    if not pool:
        print("  (Chưa có tướng nào trong bể.)")
        return

    header = f"{'Mã':<7}| {'Tên tướng':<22}| {'Hệ':<10}| {'HP':<7}| {'ATK':<7}| {'Chỉ số riêng':<20}| {'Chiến lực'}"
    separator = "-" * 97
    print(header)
    print(separator)
    for c in pool:
        cp = int(c.get_combat_power())
        print(
            f"{c.champion_id:<7}| {c.name:<22}| {c.class_name():<10}| "
            f"{c.base_hp:<7}| {c.base_atk:<7}| {c.unique_stat_label():<20}| {cp}"
        )
    print(separator)

def add_champion(pool: list):
    """
    Chức năng 2: Thêm quân cờ mới vào bể tướng.
    Hỗ trợ Warrior và Mage. Kiểm tra trùng mã (Bẫy 4).
    """
    print("\n--- THÊM TƯỚNG MỚI ---")
    print("1. Warrior (Chiến binh)")
    print("2. Mage    (Pháp sư)")

    while True:
        choice = input("Chọn hệ (1-2): ").strip()
        if choice in ("1", "2"):
            break
        print("Vui lòng chọn 1 hoặc 2.")

    class_type = "Warrior" if choice == "1" else "Mage"
    print(f"\n--- TẠO TƯỚNG {class_type.upper()} ---")
    while True:
        cid = input("Nhập mã tướng: ").strip().upper()
        if not cid:
            print("Mã tướng không được để trống.")
            continue
        if find_champion(pool, cid):
            print(f"Mã tướng '{cid}' đã tồn tại. Vui lòng nhập mã khác.")
            continue
        break

    name = input("Nhập tên tướng: ").strip() or "Unknown"
    base_hp = input_int("Nhập HP: ", min_val=0)
    base_atk = input_int("Nhập ATK: ", min_val=0)
    if base_hp <= 0:
        print("HP <= 0, tự động đặt về 100.")
    if base_atk <= 0:
        print("ATK <= 0, tự động đặt về 100.")
    if class_type == "Warrior":
        shield_bonus = input_int("Nhập Armor: ", min_val=0)
        champ = Warrior(cid, name, base_hp, base_atk, shield_bonus)
    else:
        ability_power = input_float(
            "Nhập hệ số Ability Power (VD: 1.5): ", min_val=0.1)
        champ = Mage(cid, name, base_hp, base_atk, ability_power)
    pool.append(champ)
    cp = int(champ.get_combat_power())
    print(f"\nThêm tướng {class_type} thành công!")
    print(f"Mã: {champ.champion_id} | Tên: {champ.name} | Chiến lực: {cp}")

def compare_champions(pool: list):
    """
    Chức năng 3: So sánh chiến lực 2 tướng bằng toán tử > (operator overloading).
    """
    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
    code1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
    code2 = input("Nhập mã tướng thứ hai: ").strip().upper()
    c1 = find_champion(pool, code1)
    c2 = find_champion(pool, code2)
    if not c1:
        print(f"Mã tướng [{code1}] không hợp lệ, bỏ qua!")
        return
    if not c2:
        print(f"Mã tướng [{code2}] không hợp lệ, bỏ qua!")
        return

    cp1 = int(c1.get_combat_power())
    cp2 = int(c2.get_combat_power())

    print("\nThông tin so sánh:")
    print(
        f"  {c1.champion_id} - {c1.name:<20} | Hệ: {c1.class_name():<8} | Chiến lực: {cp1}")
    print(
        f"  {c2.champion_id} - {c2.name:<20} | Hệ: {c2.class_name():<8} | Chiến lực: {cp2}")

    if c1 > c2:
        print(
            f"\nKết quả: {c1.champion_id} - {c1.name} mạnh hơn {c2.champion_id} - {c2.name}.")
    elif c2 > c1:
        print(
            f"\nKết quả: {c2.champion_id} - {c2.name} mạnh hơn {c1.champion_id} - {c1.name}.")
    else:
        print(f"\nKết quả: Hai tướng có chiến lực ngang nhau ({cp1}).")

def calculate_team_power(pool: list):
    """
    Chức năng 4: Tính tổng chiến lực đội hình bằng toán tử + (operator overloading).
    Dùng __radd__ để hỗ trợ sum() khởi đầu từ 0.
    """
    raw = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ")
    codes = [c.strip().upper() for c in raw.split(",") if c.strip()]
    if not codes:
        print("Không có mã tướng nào được nhập.")
        return

    team = []
    for code in codes:
        champ = find_champion(pool, code)
        if champ:
            team.append(champ)
        else:
            print(f"Mã tướng [{code}] không hợp lệ, bỏ qua!")  # Bẫy 3

    if not team:
        print("Không có tướng hợp lệ nào trong danh sách.")
        return

    print("\nDanh sách đội hình:")
    for i, c in enumerate(team, 1):
        cp = int(c.get_combat_power())
        print(f"  {i}. {c.champion_id} - {c.name:<20} | Chiến lực: {cp}")
    total = sum(team)
    print(f"\nTổng chiến lực đội hình: {int(total)}")


def main():
    """
    Điểm khởi chạy chương trình.
    Khởi tạo bể tướng mặc định và chạy vòng lặp menu.
    """
    champion_pool: list[Champion] = [
        Warrior("WAR01", "Rikkei Knight",   1200, 300, 150),
        Warrior("WAR02", "Steel Guardian",  1500, 250, 200),
        Mage("MAG01", "Rikkei Wizard",    800, 500, 2.5),
    ]

    menu = """
        1. Hiển thị bể tướng hiện có               
        2. Thêm quân cờ mới                        
        3. So sánh 2 quân cờ                       
        4. Tính tổng chiến lực đội hình             
        5. Thoát                                   
    """

    while True:
        print(menu)
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_champion_pool(champion_pool)
        elif choice == "2":
            add_champion(champion_pool)
        elif choice == "3":
            compare_champions(champion_pool)
        elif choice == "4":
            calculate_team_power(champion_pool)
        elif choice == "5":
            print("\nCảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()
