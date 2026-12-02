"""Chương trình menu dòng lệnh sổ quỹ Circle K. Chạy: python main.py"""
from so_quy import make_book, money, balance, running_balances, add_tx, totals, top_expenses, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    """Một dòng giao dịch: "GD001 | THU | 450.000đ"."""
    return f"{tx[0]} | {tx[1]} | {money(tx[2])}"


def view_menu(book):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm số dư sau mỗi giao dịch; 2 k giao dịch gần nhất (mới nhất trước)."""
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    choice = input("Chọn cách xem: ")

    match choice:
        case "1":
            for tx, rest in zip(book, running_balances(book)):
                print(f"{format_tx(tx)} | số dư {money(rest)}")
        case "2":
            k_text = input("Số giao dịch: ")
            try:
                k = int(k_text)
            except ValueError:
                print("Lỗi: Số giao dịch phải là số nguyên dương")
                return
            if k <= 0:
                print("Lỗi: Số giao dịch phải là số nguyên dương")
                return
            for tx in book[-k:][::-1]:
                print(format_tx(tx))
        case _:
            print("Lựa chọn không hợp lệ.")


def add_menu(book):
    """Chức năng 2: hỏi loại và số tiền; in mã mới và số dư hoặc "Lỗi: <thông báo>"."""
    kind_text = input("Loại (THU/CHI): ")
    amount_text = input("Số tiền (đồng): ")

    try:
        tx = add_tx(book, kind_text, amount_text)
    except ValueError as error:
        print("Lỗi:", error)
        return

    print(f"Đã ghi {tx[0]}. Số dư: {money(balance(book))}")


def report_menu(book):
    """Chức năng 3, menu phụ: 1 tổng thu, tổng chi, số dư; 2 top 3 khoản chi lớn nhất."""
    print("1. Tổng thu, tổng chi, số dư  2. Top 3 khoản chi lớn nhất")
    choice = input("Chọn báo cáo: ")

    match choice:
        case "1":
            thu, chi, rest = totals(book)
            print(f"Tổng thu: {money(thu)} | Tổng chi: {money(chi)} | Số dư: {money(rest)}")
        case "2":
            top = top_expenses(book, 3)
            if not top:
                print("Chưa có khoản chi nào.")
            for i, tx in enumerate(top, 1):
                print(f"{i}. {format_tx(tx)}")
        case _:
            print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian tính số dư và kích thước list sổ với n = 20.000, 40.000, 80.000."""
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    for n, ms, size in benchmark(SIZES):
        print(f"{n} | {ms:.2f} | {size}")


def main():
    """Menu do-while mô phỏng bằng while True, điều kiện thoát đặt cuối thân lặp."""
    book = make_book()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")

        match choice:
            case "1":
                view_menu(book)
            case "2":
                add_menu(book)
            case "3":
                report_menu(book)
            case "4":
                benchmark_menu()
            case "5":
                print(f"Chốt ca với số dư {money(balance(book))}. Tạm biệt!")
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        if choice == "5":
            break


if __name__ == "__main__":
    main()
