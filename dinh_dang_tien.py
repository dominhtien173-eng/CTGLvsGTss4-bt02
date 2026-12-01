
def format_money(amount):
    # Xu ly so am truoc khi thuc hien de quy
    if amount < 0:
        return "-" + format_money(-amount)

    # Truong hop co so: so tien nho hon 1000
    if amount < 1000:
        return str(amount)

    # Phan dau: bo ba chu so cuoi
    first_part = amount // 1000

    # Ba chu so cuoi
    last_part = amount % 1000

    # Dinh dang phan dau bang de quy
    formatted_first = format_money(first_part)

    # Dam bao nhom cuoi luon du 3 chu so
    if last_part < 10:
        formatted_last = "00" + str(last_part)
    elif last_part < 100:
        formatted_last = "0" + str(last_part)
    else:
        formatted_last = str(last_part)

    # Ghép phan dau, dau cham va nhom cuoi
    return formatted_first + "." + formatted_last


def receipt_line(name, amount):
    # Loai bo khoang trang dau, cuoi va khoang trang thua giua cac tu
    cleaned_name = " ".join(name.split())

    # Neu ten trong thi su dung ten mac dinh
    if cleaned_name == "":
        cleaned_name = "Không rõ người nhận"

    # Tao dong bien lai
    return "Chuyển tiền cho " + cleaned_name + ": " + format_money(amount) + "đ"


# ==============================
# KICH BAN CHAY THU
# ==============================

print(format_money(0))
print(format_money(950))
print(format_money(1000))
print(format_money(1005))
print(format_money(45000))
print(format_money(1234567))
print(format_money(1000005))
print(format_money(2500000000))
print(format_money(-1500000))

print(receipt_line("  Nguyễn   Văn An  ", 1005000))
print(receipt_line("   ", 20000))
