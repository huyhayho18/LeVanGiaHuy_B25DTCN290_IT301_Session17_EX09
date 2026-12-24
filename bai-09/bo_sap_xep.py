"""Bộ sắp xếp kết quả tìm chuyến FUTA bằng Merge sort ổn định."""

CRITERIA = {
    "giá tăng": 2,
    "giờ sớm": 1,
    "đánh giá cao": 3,
}


def normalize(criterion):
    """Có sẵn. Chuẩn hóa tên tiêu chí: bỏ khoảng trắng hai đầu, đổi chữ thường."""
    return criterion.strip().lower()


def _merge(left, right, key):
    """Trộn hai nửa đã xếp; dùng <= để giữ thứ tự mở bán khi bằng nhau (ổn định)."""
    merged = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        # Bảo đảm tính ổn định: ưu tiên phần tử bên trái khi khóa bằng nhau.
        if key(left[i]) <= key(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def merge_sort_by(items, key):
    """Merge sort theo hàm key, trả list mới xếp tăng, ổn định, không sửa items."""
    n = len(items)
    if n <= 1:
        return list(items)
    mid = n // 2
    left = merge_sort_by(items[:mid], key)
    right = merge_sort_by(items[mid:], key)
    return _merge(left, right, key)


def sort_trips(trips, criterion):
    """Trả list mới theo tiêu chí (giá tăng, giờ sớm, đánh giá cao) hoặc thông báo lỗi."""
    norm = normalize(criterion)
    if norm not in CRITERIA:
        return f"Tiêu chí không hợp lệ: {norm}"
    col = CRITERIA[norm]
    if norm == "đánh giá cao":
        return merge_sort_by(trips, lambda trip: -trip[col])
    return merge_sort_by(trips, lambda trip: trip[col])


def summary(trips, criterion):
    """Trả dòng hiển thị <tiêu chí>: <mã>, ... hoặc thông báo lỗi / Không có chuyến."""
    norm = normalize(criterion)
    if norm not in CRITERIA:
        return f"Tiêu chí không hợp lệ: {norm}"
    if not trips:
        return "Không có chuyến"
    ordered = sort_trips(trips, norm)
    codes = ", ".join(trip[0] for trip in ordered)
    return f"{norm}: {codes}"


if __name__ == "__main__":
    trips = [
        ("FT105", "13:00", 290, 4.6),
        ("FT101", "05:30", 250, 4.8),
        ("FT108", "06:30", 290, 4.9),
        ("FT103", "09:15", 250, 4.6),
        ("FT102", "07:00", 310, 4.8),
        ("FT110", "10:00", 275, 4.6),
    ]
    print(summary(trips, "giá tăng"))
    print(summary(trips, "giờ sớm"))
    print(summary(trips, "đánh giá cao"))
    print(summary(trips, "mới nhất"))
    print(summary([], "giờ sớm"))
    print("List gốc:", ", ".join(trip[0] for trip in trips))