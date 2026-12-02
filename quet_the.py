"""Nghiệp vụ nhật ký quẹt thẻ ra vào tòa nhà văn phòng Viettel Tower.

Mỗi lượt quẹt là một list: [mã thẻ, giờ quẹt tính bằng phút từ 00:00]. Nhật ký xếp theo thời gian, cũ trước mới sau.
"""
import timeit

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    """Có sẵn. Trả về bản sao nhật ký mẫu."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    """Có sẵn. Nhật ký giả lập n lượt (xếp theo thời gian) dùng để đo hiệu năng."""
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    """Có sẵn. 485 -> "08:05"."""
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    """Đổi "HH:MM" thành số phút từ 00:00. Sai dạng hoặc ngoài 00:00-23:59 báo
    ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")."""
    s = text.strip()
    if len(s) != 5 or s[2] != ":":
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")
    for c in s[0:2] + s[3:5]:
        if c < "0" or c > "9":
            raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")
    h = int(s[0:2])
    m = int(s[3:5])
    if h < 0 or h > 23 or m < 0 or m > 59:
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")
    return h * 60 + m


def latest(logs, k):
    """List k lượt gần nhất, mới nhất trước (ít hơn k thì trả tất cả); không làm đổi logs."""
    res = []
    n = len(logs)
    stop = n - k
    if stop < 0:
        stop = 0
    for i in range(n - 1, stop - 1, -1):  # lấy từ cuối ngược lại O(k)
        res.append(logs[i][:])
    return res


def add_swipe(logs, card, time_text):
    """Ghi lượt quẹt vào cuối nhật ký, trả về lượt mới. Lỗi (nhật ký giữ nguyên):
    "Mã thẻ phải gồm VT và 4 chữ số", thông báo của parse_time,
    "Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)"."""
    ma = card.strip().upper()
    if len(ma) != 6 or ma[0:2] != "VT":
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")
    for c in ma[2:6]:
        if c < "0" or c > "9":
            raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")
    phut = parse_time(time_text)
    if len(logs) > 0 and phut < logs[-1][1]:
        raise ValueError(f"Giờ quẹt không được sớm hơn lượt trước ({to_text(logs[-1][1])})")
    luot = [ma, phut]
    logs.append(luot)  # thêm vào cuối list O(1)
    return luot


def count_card(logs, card):
    """Số lượt quẹt của một thẻ (không phân biệt hoa thường)."""
    ma = card.strip().upper()
    dem = 0
    for log in logs:  # duyệt hết nhật ký O(n), bộ nhớ O(1)
        if log[0] == ma:
            dem += 1
    return dem


def busiest_hour(logs):
    """(giờ đông nhất 0-23, số lượt trong giờ đó); bằng nhau lấy giờ sớm hơn; nhật ký rỗng trả (None, 0).
    Dùng một list 24 bộ đếm: bộ nhớ phụ không tăng theo số lượt."""
    if len(logs) == 0:
        return None, 0
    counts = [0] * 24  # cố định 24 ô nên bộ nhớ phụ O(1)
    for log in logs:   # duyệt 1 vòng O(n)
        counts[log[1] // 60] += 1
    gio_max = 0
    sl_max = counts[0]
    for h in range(1, 24):
        if counts[h] > sl_max:
            sl_max = counts[h]
            gio_max = h
    return gio_max, sl_max


def benchmark(sizes, number=10):
    """Đo bằng timeit trên make_big_logs(n) với từng n trong sizes. Trả về list bộ
    (n, ms một lần count_card(logs, "VT1000"), ms một lần busiest_hour(logs))."""
    rows = []
    for n in sizes:
        logs = make_big_logs(n)
        t1 = timeit.timeit(lambda: count_card(logs, "VT1000"), number=number) * 1000 / number
        t2 = timeit.timeit(lambda: busiest_hour(logs), number=number) * 1000 / number
        rows.append((n, t1, t2))
    return rows
