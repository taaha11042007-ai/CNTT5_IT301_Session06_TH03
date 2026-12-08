
import re

SAMPLE = [
    ["PC1001", "MOI", 120000],
    ["PC1002", "HUY", 45000],
    ["PC1003", "MOI", 89000],
    ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1006", "MOI", 310000],
]


def make_orders():
    return [order.copy() for order in SAMPLE]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    code = code.strip().upper()

    if re.fullmatch(r"PC\d{4}", code) is None:
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    try:
        amount = int(amount_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số tiền phải là số nguyên dương")

    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    orders.append([code, "MOI", amount])


def cancel_order(orders, code):
    code = code.strip().upper()
    count = 0

    for order in orders:
        if order[0] == code and order[1] == "MOI":
            order[1] = "HUY"
            count += 1

    if count == 0:
        raise ValueError(f"Không có đơn {code} đang chờ")

    return count


def compact(orders):
    write = 0
    assignments = 0

    for read in range(len(orders)):
        if orders[read][1] == "MOI":
            if write != read:
                orders[write], orders[read] = orders[read], orders[write]
                assignments += 2

            write += 1

    return write, assignments


def drop_cancelled(orders):
    write = 0
    original_length = len(orders)

    for read in range(original_length):
        if orders[read][1] == "MOI":
            if write != read:
                orders[write] = orders[read]

            write += 1

    removed = original_length - write
    del orders[write:]

    return removed


def merge_duplicates(orders):
    if not orders:
        return 0

    write = 1
    original_length = len(orders)

    for read in range(1, original_length):
        if orders[read][0] != orders[write - 1][0]:
            if write != read:
                orders[write] = orders[read]

            write += 1

    removed = original_length - write
    del orders[write:]

    return removed


def reverse_in_place(orders):
    left = 0
    right = len(orders) - 1

    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1
