"""Chương trình menu dòng lệnh tính cước taxi Vinasun. Chạy: python main.py"""
from cuoc_taxi import LIMITS, RATES, NAMES, money, show_km, check_car, parse_km, tier_of, fare, many_trips


def show_menu(car):
    """In menu chính kèm loại xe đang chọn."""
    print()
    print("===== VINASUN - TÍNH CƯỚC (%s) =====" % NAMES[car].upper())
    print("1. Xem bảng cước")
    print("2. Chọn loại xe")
    print("3. Tính cước một chuyến")
    print("4. Tính cước nhiều chuyến")
    print("5. Thoát")


def show_rates(car):
    """In bảng cước của loại xe."""
    for number, rate in enumerate(RATES[car], 1):
        if number <= len(LIMITS):
            limit = "đến " + show_km(LIMITS[number - 1])
        else:
            limit = "trên " + show_km(LIMITS[-1])
        print("Bậc %d (%s): %s/km" % (number, limit, money(rate)))


def show_trip(tenths, tier, cost):
    """In một chuyến; bậc hiển thị đếm từ 1."""
    print("%s | bậc %d | %s" % (show_km(tenths), tier + 1, money(cost)))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    car = "4"
    while True:
        try:
            show_menu(car)
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_rates(car)
            elif choice == "2":
                car = check_car(input("Loại xe (4 hoặc 7): "))
                print("Đang tính cho %s" % NAMES[car])
            elif choice == "3":
                tenths = parse_km(input("Quãng đường (km): "))
                show_trip(tenths, tier_of(tenths), fare(car, tenths))
            elif choice == "4":
                trips = many_trips(car, input("Các quãng đường (cách nhau bằng ;): "))
                for trip in trips:
                    show_trip(*trip)
                print("Tổng %d chuyến: %s" % (len(trips), money(sum(cost for _, _, cost in trips))))
            elif choice == "5":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print("Lỗi: %s" % error)
        except (EOFError, KeyboardInterrupt):
            # Hết dữ liệu nhập hoặc người dùng bấm Ctrl+C: thoát êm
            print()
            break


if __name__ == "__main__":
    main()