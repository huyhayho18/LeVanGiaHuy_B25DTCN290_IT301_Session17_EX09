# Phân tích và thiết kế: bộ sắp xếp kết quả tìm chuyến

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `merge_sort_by` | `items: list/sequence`, `key: Callable` | `list` mới đã xếp tăng theo `key`, giữ ổn định | Rỗng / 1 phần tử: bản sao list mới; không sửa `items` |
| `sort_trips` | `trips: list[tuple]`, `criterion: str` | `list[tuple]` mới theo tiêu chí | Tiêu chí sai (Bẫy 1): `Tiêu chí không hợp lệ: <norm>`; 1 chuyến (Bẫy 4): list mới 1 phần tử |
| `summary` | `trips: list[tuple]`, `criterion: str` | `<norm>: <mã1>, <mã2>, ...` | Rỗng (Bẫy 4): `Không có chuyến`; tiêu chí sai: `Tiêu chí không hợp lệ: <norm>` |

## 2. Giải thuật merge_sort_by và lưu đồ

- **B1:** Nếu `len(items) <= 1`, trả về `list(items)`.
- **B2:** Tính `mid = len(items) // 2`, chia thành hai nửa `left = items[:mid]`, `right = items[mid:]`.
- **B3:** Đệ quy gọi `merge_sort_by` trên `left` và `right`.
- **B4:** Trộn hai nửa bằng con trỏ `i`, `j`: nếu `key(left[i]) <= key(right[j])` thì lấy `left[i]`, ngược lại lấy `right[j]`.
- **B5:** Nối phần dư của `left` và `right`, trả về danh sách đã trộn.

Lưu đồ:
`[Bắt đầu] -> [len <= 1?] --Yes--> [Trả list(items)]`
`        --No--> [Chia mid] -> [Sort trái & phải] -> [Trộn với <=] -> [Trả kết quả]`

Dòng bảo đảm tính ổn định: điều kiện `key(left[i]) <= key(right[j])` trong `_merge` (khi bằng nhau luôn lấy bên trái trước).

## 3. Chiều giảm mà vẫn ổn định

Với `đánh giá cao`, dùng khóa đổi dấu `lambda trip: -trip[3]` kết hợp Merge sort ổn định tốt hơn cách "xếp tăng rồi đảo ngược list":
- Trên ba chuyến cùng `4.6` điểm (`FT105`, `FT103`, `FT110`), đổi dấu giữ nguyên thứ tự `FT105, FT103, FT110`.
- Cách xếp tăng rồi đảo ngược sẽ làm đảo thứ tự các phần tử bằng nhau (trừ khi đảo từng nhóm điểm), gây sai quy định hiển thị.

## 4. Cây chia và các lần trộn (giá tăng)

Danh sách gốc: `FT105(290), FT101(250), FT108(290), FT103(250), FT102(310), FT110(275)`.
- Chia: `[FT105, FT101, FT108]` và `[FT103, FT102, FT110]`, tiếp tục chia tới kích thước 1.
- Trộn:
  - `[FT101(250), FT105(290)]` + `[FT108(290)]` -> `[FT101(250), FT105(290), FT108(290)]` (giữ `FT105` trước `FT108`).
  - `[FT103(250), FT102(310)]` + `[FT110(275)]` -> `[FT102(310), FT103(250), FT110(275)]` (sau khi sắp theo giá: `[FT103(250), FT110(275), FT102(310)]`).
  - Trộn cuối: `FT101, FT103, FT110, FT105, FT108, FT102` (giữ `FT101` trước `FT103` vì cùng giá `250`).

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `summary(TRIPS, "  GIÁ TĂNG ")` (Bẫy 1) | `giá tăng: FT101, FT103, FT110, FT105, FT108, FT102` | Khớp |
| `summary(TRIPS, "đánh giá cao")` (Bẫy 2) | `đánh giá cao: FT108, FT101, FT102, FT105, FT103, FT110` | Khớp |
| `sort_trips(trips, "giá tăng")` (Bẫy 3) | Không sửa `trips`, trả list mới | Khớp |
| `summary([], "giờ sớm")` (Bẫy 4) | `Không có chuyến` | Khớp |
| `sort_trips([TRIPS[0]], "đánh giá cao")` | `[TRIPS[0]]` | Khớp |
| 20.000 chuyến, `"giá tăng"` (Bẫy 5) | Khớp `sorted`, xong < 2s | Khớp (~0.30s) |

## 6. Độ phức tạp

- **Thời gian:** `O(n log n)` ở mọi trường hợp (tốt nhất, trung bình, xấu nhất).
- **Bộ nhớ phụ:** `O(n)` do tạo các list mới khi chia và trộn.
- **Ước lượng `n = 20.000`:** `n * log2(n) ≈ 20.000 * 14.3 ≈ 286.000` đơn vị so sánh/trộn (thực tế chạy ~0.30s), nhanh hơn nhiều so với Insertion sort trường hợp xấu nhất `O(n^2) ≈ 2 * 10^8` phép so sánh.