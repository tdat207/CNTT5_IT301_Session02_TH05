"""Chương trình menu dòng lệnh nhật ký quẹt thẻ Viettel Tower. Chạy: python main.py"""
from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    """Chức năng 1: hỏi số lượt k (số nguyên dương), in k lượt gần nhất "<i>. <HH:MM> | <mã thẻ>"."""
    s = input("Số lượt cần xem: ").strip()
    if s == "" or not s.isdigit() or int(s) <= 0:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return
    k = int(s)
    ds = latest(logs, k)
    for i in range(len(ds)):
        print(f"{i + 1}. {to_text(ds[i][1])} | {ds[i][0]}")


def add_menu(logs):
    """Chức năng 2: hỏi mã thẻ, giờ quẹt; in kết quả hoặc "Lỗi: <thông báo>"."""
    ma = input("Mã thẻ: ")
    gio = input("Giờ quẹt (HH:MM): ")
    try:
        luot = add_swipe(logs, ma, gio)
        print(f"Đã ghi lượt {luot[0]} lúc {to_text(luot[1])}. Tổng {len(logs)} lượt.")
    except ValueError as e:
        print("Lỗi:", e)


def search_menu(logs):
    """Chức năng 3, menu phụ: 1 số lượt của một thẻ, 2 giờ đông nhất."""
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    chon = input("Chọn tra cứu: ").strip()
    if chon == "1":
        ma = input("Mã thẻ: ").strip().upper()
        dem = count_card(logs, ma)
        print(f"Thẻ {ma} quẹt {dem} lượt.")
    elif chon == "2":
        h, sl = busiest_hour(logs)
        if h is None:
            print("Chưa có lượt quẹt nào.")
        else:
            print(f"Giờ đông nhất: {h:02d}:00-{h:02d}:59 với {sl} lượt.")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian của hai thao tác với n = 20.000, 40.000, 80.000 và tỉ lệ so với n trước đó."""
    rows = benchmark(SIZES)
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    prev1 = 0
    prev2 = 0
    for i in range(len(rows)):
        n, t1, t2 = rows[i]
        if i == 0:
            print(f"{n} | {t1:.2f} | {t2:.2f}")
        else:
            r1 = t1 / prev1
            r2 = t2 / prev2
            print(f"{n} | {t1:.2f} (x{r1:.1f}) | {t2:.2f} (x{r2:.1f})")
        prev1 = t1
        prev2 = t2


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    logs = make_logs()
    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()
        if chon == "1":
            latest_menu(logs)
        elif chon == "2":
            add_menu(logs)
        elif chon == "3":
            search_menu(logs)
        elif chon == "4":
            benchmark_menu()
        elif chon == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
