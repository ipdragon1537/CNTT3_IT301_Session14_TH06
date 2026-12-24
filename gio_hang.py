"""Giỏ hàng Hasaki: gộp sản phẩm trùng, giữ thứ tự thêm, đo bộ nhớ list, set, dict."""
import sys


def parse_line(text):
    """(SKU in hoa, số lượng) từ chuỗi "SKU xSỐ"; SKU 4 đến 10 chữ cái hoặc chữ số, số lượng 1 đến 50."""
    cleaned = text.strip()
    parts = cleaned.split()
    if len(parts) != 2 or not parts[1].startswith("x"):
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned}")

    sku_part = parts[0]
    qty_part = parts[1][1:]

    if not (4 <= len(sku_part) <= 10 and sku_part.isascii() and sku_part.isalnum()):
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned}")
    if not (qty_part.isascii() and qty_part.isdigit()):
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned}")

    quantity = int(qty_part)
    if not (1 <= quantity <= 50):
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned}")

    return sku_part.upper(), quantity


def add_item(cart, text):
    """Thêm vào giỏ (dict SKU -> số lượng, giữ thứ tự thêm lần đầu); trả (SKU, số lượng mới)."""
    sku, quantity = parse_line(text)
    new_quantity = cart.get(sku, 0) + quantity
    if new_quantity > 50:
        raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")
    cart[sku] = new_quantity
    return sku, new_quantity


def remove_item(cart, sku_text):
    """Bỏ sản phẩm khỏi giỏ; trả số lượng đã bỏ."""
    sku = sku_text.strip().upper()
    if sku not in cart:
        raise ValueError(f"Giỏ không có {sku}")
    return cart.pop(sku)


def merge_lines(cart, pasted):
    """Gộp nhiều dòng cách nhau dấu chấm phẩy vào giỏ; kiểm tra hết trước khi thêm (lỗi thì giỏ không đổi). Trả số dòng."""
    raw_lines = pasted.split(";")
    parsed_items = [parse_line(line) for line in raw_lines]
    pending = {}
    for sku, quantity in parsed_items:
        current_quantity = pending.get(sku, cart.get(sku, 0))
        new_quantity = current_quantity + quantity
        if new_quantity > 50:
            raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")
        pending[sku] = new_quantity

    for sku, new_quantity in pending.items():
        cart[sku] = new_quantity

    return len(parsed_items)


def memory_report(sizes):
    """Mỗi n: (n, byte list, byte set, byte dict) của riêng vùng chứa với n SKU khác nhau (sys.getsizeof)."""
    report = []
    for n in sizes:
        sku_list = [f"HS{i:06d}" for i in range(n)]
        sku_set = set(sku_list)
        sku_dict = dict.fromkeys(sku_list, 1)
        report.append((
            n,
            sys.getsizeof(sku_list),
            sys.getsizeof(sku_set),
            sys.getsizeof(sku_dict),
        ))
    return report
