"""Nghiệp vụ sổ quỹ tiền mặt trong ca của cửa hàng tiện lợi Circle K Lê Lợi.

Mỗi giao dịch là một list: [mã giao dịch, loại "THU" hoặc "CHI", số tiền (đồng)]. Sổ xếp theo thời gian.
"""
import sys
import timeit

OPENING = 2000000          # tiền quỹ đầu ca
SAMPLE_BOOK = [
    ["GD001", "THU", 450000], ["GD002", "CHI", 120000], ["GD003", "THU", 980000],
    ["GD004", "CHI", 300000], ["GD005", "THU", 215000], ["GD006", "CHI", 75000],
]


def make_book():
    """Có sẵn. Trả về bản sao sổ quỹ mẫu."""
    return [tx[:] for tx in SAMPLE_BOOK]


def make_big_book(n):
    """Tạo sổ quỹ giả lập n giao dịch dùng để đo hiệu năng."""
    book = []
    for k in range(n):
        ma_gd = f"GD{k + 1:03d}"
        loai_gd = "THU" if (k % 3 != 0) else "CHI"
        so_tien = 1000 + ((k % 7) * 500)

        book.append([ma_gd, loai_gd, so_tien])
    return book


def money(amount):
    """Có sẵn. 3150000 -> "3.150.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def balance(book):
    """Số dư cuối = OPENING + tổng THU - tổng CHI."""
    thu = sum(tx[2] for tx in book if tx[1] == "THU")
    chi = sum(tx[2] for tx in book if tx[1] == "CHI")
    return OPENING + thu - chi


def running_balances(book):
    """List số dư ngay sau từng giao dịch, theo thứ tự sổ. Phải làm trong một lượt duyệt (O(n)),
    không tính lại từ đầu cho mỗi dòng."""
    result = []
    current = OPENING
    for tx in book:
        if tx[1] == "THU":
            current += tx[2]
        else:
            current -= tx[2]
        result.append(current)
    return result


def next_code(book):
    """Mã giao dịch tiếp theo: "GD" + số thứ tự (ít nhất 3 chữ số), số thứ tự = số giao dịch hiện có + 1."""
    return f"GD{len(book) + 1:03d}"


def add_tx(book, kind_text, amount_text):
    """Ghi giao dịch vào cuối sổ, trả về giao dịch mới. Lỗi (sổ giữ nguyên):
    "Loại giao dịch phải là THU hoặc CHI", "Số tiền phải là số nguyên dương",
    "Không đủ tiền trong quỹ: số dư <tiền>" (khi CHI lớn hơn số dư)."""
    kind = kind_text.strip().upper()
    if kind not in ("THU", "CHI"):
        raise ValueError("Loại giao dịch phải là THU hoặc CHI")

    try:
        amount = int(amount_text)
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên dương")
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    if kind == "CHI" and amount > balance(book):
        raise ValueError(f"Không đủ tiền trong quỹ: số dư {money(balance(book))}")

    tx = [next_code(book), kind, amount]
    book.append(tx)
    return tx


def totals(book):
    """(tổng THU, tổng CHI, số dư cuối)."""
    thu = sum(tx[2] for tx in book if tx[1] == "THU")
    chi = sum(tx[2] for tx in book if tx[1] == "CHI")
    return thu, chi, OPENING + thu - chi


def top_expenses(book, k):
    """k khoản CHI lớn nhất, lớn trước; bằng nhau giữ thứ tự trong sổ; không làm đổi book."""
    expenses = [tx for tx in book if tx[1] == "CHI"]
    expenses.sort(key=lambda tx: -tx[2])
    return expenses[:k]


def benchmark(sizes, number=10):
    """Với từng n trong sizes, trên make_big_book(n): đo bằng timeit thời gian một lần balance (ms)
    và lấy sys.getsizeof của list sổ (byte). Trả về list bộ (n, ms, byte)."""
    rows = []
    for n in sizes:
        book = make_big_book(n)
        ms = timeit.timeit(lambda: balance(book), number=number) / number * 1000
        rows.append((n, ms, sys.getsizeof(book)))
    return rows
