
"""Báo cáo khách hàng thân thiết của gian hàng Shopee."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""

    # Chuẩn hóa mã khách: bỏ khoảng trắng và chuyển thành chữ hoa.
    normalized = []
    for b in buyers:
        normalized.append(b.strip().upper())

    result = []

    # count() duyệt toàn bộ list để đếm số đơn của từng khách.
    for b in normalized:
        if normalized.count(b) >= min_orders and b not in result:
            result.append(b)

    # Sắp xếp mã khách theo thứ tự tăng dần.
    result.sort()

    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp nhanh hơn bằng cách sắp xếp rồi đếm các nhóm khách."""

    # Tạo list mới đã chuẩn hóa và sắp xếp, không sửa list đầu vào.
    normalized = []
    for b in buyers:
        normalized.append(b.strip().upper())

    normalized.sort()

    result = []
    i = 0

    # Các mã khách giống nhau nằm cạnh nhau sau khi sắp xếp.
    while i < len(normalized):
        customer = normalized[i]
        count = 0

        while i < len(normalized) and normalized[i] == customer:
            count += 1
            i += 1

        if count >= min_orders:
            result.append(customer)

    return result


if __name__ == "__main__":
    # Sáu bộ dữ liệu dùng để kiểm chứng mã AI.
    test_cases = [
        (["KH01", "KH01"], 2),
        (["kh03 ", "KH03"], 0),
        (["KH09", "KH02", "KH09", "KH02"], 1),
        ([" kh01", "KH01", "kh01 "], 2),
        (["KH05", "KH05", "KH05"], 3),
        (["KH04", "KH03", "KH02"], 1)
    ]

    for i, (buyers, min_orders) in enumerate(test_cases, 1):
        print(f"\nBộ {i}:")
        print("Dữ liệu:", buyers)
        print("Ngưỡng:", min_orders)
        print("Mã AI:", loyal_customers(buyers, min_orders))
        print("Sau khi sửa:", loyal_customers_fast(buyers, min_orders))

    # Đo thời gian với 50.000 đơn của 25.000 khách.
    import time

    large_buyers = []
    for i in range(25000):
        customer = "KH" + str(i).zfill(5)
        large_buyers.append(customer)
        large_buyers.append(customer)

    start = time.perf_counter()
    loyal_customers(large_buyers, 2)
    end = time.perf_counter()
    print("\nThời gian hàm loyal_customers:", round(end - start, 4), "giây")

    start = time.perf_counter()
    loyal_customers_fast(large_buyers, 2)
    end = time.perf_counter()
    print("Thời gian hàm loyal_customers_fast:", round(end - start, 4), "giây")
