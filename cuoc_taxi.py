"""Tính cước taxi Vinasun theo bậc quãng đường: tra bậc bằng bisect, cước lũy tiến theo từng bậc."""
import re
from bisect import bisect_left

LIMITS = [10, 100, 300]  # ngưỡng bậc theo đơn vị 0,1 km: đến 1 km, đến 10 km, đến 30 km, trên 30 km
RATES = {"4": [12000, 15800, 13600, 11000], "7": [13000, 17600, 15000, 12400]}  # đồng/km mỗi bậc
NAMES = {"4": "xe 4 chỗ", "7": "xe 7 chỗ"}


def money(value):
    """Có sẵn. 188200 -> "188.200đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def show_km(tenths):
    """Có sẵn. 125 -> "12.5 km"."""
    return "%d.%d km" % (tenths // 10, tenths % 10)


def check_car(text):
    """Loại xe "4" hoặc "7"; trả chuỗi đã bỏ khoảng trắng."""
    car = text.strip()
    if car not in RATES:
        raise ValueError("Loại xe phải là 4 hoặc 7")
    return car


def parse_km(text):
    """Đọc quãng đường "12.5" (tối đa một chữ số thập phân, 0.1 đến 999.9); trả số nguyên theo đơn vị 0,1 km."""
    match = re.fullmatch(r"([0-9]+)(?:\.([0-9]))?", text.strip())
    # Ghép phần nguyên và chữ số thập phân thành số nguyên, không dùng float
    tenths = int(match.group(1)) * 10 + int(match.group(2) or 0) if match else 0
    if not 1 <= tenths <= 9999:
        raise ValueError("Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân")
    return tenths


def tier_of(tenths):
    """Bậc (0 đến 3) của quãng đường; ngưỡng thuộc bậc dưới ("đến 10 km" gồm 10 km). Dùng bisect, không if."""
    return bisect_left(LIMITS, tenths)


def fare(car, tenths):
    """Cước lũy tiến (đồng): mỗi bậc tính phần quãng đường nằm trong bậc đó nhân đơn giá của bậc."""
    total = 0
    low = 0  # điểm bắt đầu của bậc đang tính
    # Bậc cuối không có ngưỡng trên nên lấy chính quãng đường làm điểm cuối
    for high, rate in zip(LIMITS + [tenths], RATES[car]):
        if tenths <= low:
            break
        total += (min(tenths, high) - low) * rate // 10
        low = high
    return total


def many_trips(car, text):
    """Đọc "12.5; 0.8; 31" (bỏ phần rỗng); trả list (quãng đường, bậc, cước). Sai một chuyến thì báo "Chuyến thứ <k>: <lỗi>"."""
    parts = [part.strip() for part in text.split(";") if part.strip()]
    if not parts:
        raise ValueError("Chưa nhập chuyến nào")
    trips = []
    for number, part in enumerate(parts, 1):
        try:
            tenths = parse_km(part)
        except ValueError as error:
            raise ValueError("Chuyến thứ %d: %s" % (number, error))
        trips.append((tenths, tier_of(tenths), fare(car, tenths)))
    return trips