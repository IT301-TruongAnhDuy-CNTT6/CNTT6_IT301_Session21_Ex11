# Phân tích và thiết kế: kỳ nghỉ k đêm rẻ nhất

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `window_totals(nightly, k)` | `nightly`: list số nguyên, mỗi phần tử là giá một đêm; `k`: số nguyên | List số nguyên chứa tổng giá của từng cửa sổ k đêm liên tiếp; độ dài `len(nightly) - k + 1` | `k <= 0`: phát sinh `ValueError("số đêm phải lớn hơn 0")`; `k > len(nightly)`: trả `[]`; `k = 1`: trả các giá trong `nightly`; `k = len(nightly)`: trả list có đúng một tổng; bảng giá rỗng với `k > 0`: trả `[]` |
| `cheapest_stay(nightly, k)` | `nightly`: list số nguyên; `k`: số nguyên dương | Tuple `(ngày_nhận_phòng, tổng_giá)` của cửa sổ rẻ nhất | Nếu nhiều cửa sổ cùng rẻ nhất thì lấy ngày nhỏ nhất; `k > len(nightly)` hoặc bảng giá rỗng thì trả `None`; `k <= 0` phát sinh cùng `ValueError` |
| `stays_within(nightly, k, budget)` | `nightly`: list số nguyên; `k`: số nguyên dương; `budget`: số nguyên | List chỉ số ngày nhận phòng tăng dần có tổng giá `<= budget` | Bằng ngân sách vẫn được chọn; không có cửa sổ vừa ngân sách thì trả `[]`; không có cửa sổ hoặc bảng giá rỗng cũng trả `[]`; `k <= 0` phát sinh cùng `ValueError` |
| `stay_report(nightly, k, budget)` | `nightly`: list số nguyên; `k`: số nguyên; `budget`: số nguyên | List gồm hai chuỗi: ngày/tổng của kỳ nghỉ rẻ nhất và các ngày vừa ngân sách | `k > len(nightly)`: trả đúng một dòng `"<k> đêm: bảng giá chỉ có <n> đêm"`; bảng giá rỗng cũng theo quy tắc này; `k <= 0`: phát sinh `ValueError("số đêm phải lớn hơn 0")` |

Các hàm không thay đổi dữ liệu `nightly`. Chỉ số ngày bắt đầu từ 0. Một kỳ nghỉ nhận phòng ngày `d` và ở `k` đêm sử dụng các giá từ `nightly[d]` đến `nightly[d + k - 1]`.

## 2. Quy trình bốn bước

**Bước 1 – Tính lại từ đầu.** Với mỗi ngày nhận phòng `d`, cách trực tiếp lấy đoạn `nightly[d:d + k]` rồi cộng đủ k giá. Cách này dễ hiểu và dùng làm lời giải đối chiếu cho dữ liệu nhỏ.

**Bước 2 – Tìm phần việc lặp thừa.** Hai kỳ nghỉ liên tiếp có phần lớn các đêm giống nhau. Cửa sổ bắt đầu ở `d` gồm các đêm `d ... d + k - 1`; cửa sổ kế tiếp bắt đầu ở `d + 1` gồm `d + 1 ... d + k`. Có `k - 1` đêm được giữ nguyên, chỉ khác một đêm bị bỏ ở đầu và một đêm mới thêm ở cuối.

**Bước 3 – Bỏ phần lặp bằng cửa sổ trượt.** Cộng tổng của cửa sổ đầu một lần. Khi trượt từ cửa sổ bắt đầu ngày `d` sang ngày `d + 1`, cập nhật:

`total_mới = total_cũ + nightly[d + k] - nightly[d]`

Trong mã, vòng lặp dùng `i` là chỉ số đêm mới được thêm, nên công thức viết thành `total += nightly[i] - nightly[i - k]`. Mỗi lần trượt chỉ có một phép cộng và một phép trừ, không cộng lại cả k đêm.

**Bước 4 – Đối chiếu.** Dùng cách tính trực tiếp `sum(nightly[d:d + k])` trên nhiều dữ liệu nhỏ để so sánh với `window_totals`. Bộ test có 300 dữ liệu ngẫu nhiên và kiểm tra thêm các trường hợp biên. Ngoài ra, chạy bộ test hiệu năng với 365.000 đêm và `k = 90.000` để xác nhận thuật toán không tính lại toàn bộ từng cửa sổ.

## 3. Giải thuật `window_totals` và lưu đồ

Các bước thực hiện:

- **B1.** Nếu `k <= 0`, phát sinh `ValueError("số đêm phải lớn hơn 0")`.
- **B2.** Gọi `n = len(nightly)`. Nếu `k > n`, trả `[]` vì không tạo được kỳ nghỉ đủ k đêm.
- **B3.** Khởi tạo `total = 0`, cộng lần lượt `nightly[0]` đến `nightly[k - 1]` để tính cửa sổ đầu tiên.
- **B4.** Tạo `totals = [total]`; đây là tổng của kỳ nghỉ nhận phòng ngày 0.
- **B5.** Cho `i` chạy từ `k` đến `n - 1`. Mỗi bước cộng giá đêm mới `nightly[i]`, trừ giá đêm rời cửa sổ `nightly[i - k]`, sau đó thêm tổng mới vào `totals`.
- **B6.** Trả `totals`. Mỗi phần tử ở vị trí `d` là tổng của kỳ nghỉ nhận phòng ngày `d`.

Lưu đồ:

```mermaid
flowchart TD
    A([Bắt đầu]) --> B{ k <= 0? }
    B -- Có --> C[Phát sinh ValueError]
    B -- Không --> D{ k > số đêm? }
    D -- Có --> E[Trả về list rỗng]
    D -- Không --> F[Cộng k đêm đầu tiên]
    F --> G[Đưa tổng đầu tiên vào danh sách]
    G --> H{Còn đêm mới?}
    H -- Có --> I[Cộng đêm mới, trừ đêm cũ]
    I --> J[Thêm tổng mới vào danh sách]
    J --> H
    H -- Không --> K[Trả về danh sách tổng]
    C --> L([Kết thúc])
    E --> L
    K --> L
```

## 4. Chạy tay k = 3

Dữ liệu mẫu:

`nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]`

Cửa sổ đầu tiên nhận ngày 0 gồm `800 + 800 + 950 = 2550`. Sáu lần trượt đầu tiên:

| i | Thêm `nightly[i]` | Bớt `nightly[i - 3]` | Tổng mới | Ngày nhận phòng |
|---:|---:|---:|---:|---:|
| 3 | 1200 | 800 | 2550 + 1200 - 800 = **2950** | 1 |
| 4 | 1200 | 800 | 2950 + 1200 - 800 = **3350** | 2 |
| 5 | 800 | 950 | 3350 + 800 - 950 = **3200** | 3 |
| 6 | 750 | 1200 | 3200 + 750 - 1200 = **2750** | 4 |
| 7 | 750 | 1200 | 2750 + 750 - 1200 = **2300** | 5 |
| 8 | 800 | 800 | 2300 + 800 - 800 = **2300** | 6 |

Hai cửa sổ bắt đầu ngày 5 và ngày 6 cùng có tổng 2300. Khi tìm ngày rẻ nhất, chương trình chỉ cập nhật khi tổng mới **nhỏ hơn** tổng tốt nhất (`<`), không cập nhật khi bằng nhau. Vì vậy kết quả là ngày 5, ngày sớm hơn.

## 5. Bộ dữ liệu thử

Các kết quả chạy thật dưới đây được lấy bằng cách gọi trực tiếp bốn hàm trong `ky_nghi_re_nhat.py`.

| Đầu vào | Kết quả mong đợi (tính tay) | Kết quả chạy thật |
|---|---|---|
| Đầu tuần: `nightly=[800, 900, 1000]`, `k=1`, `budget=850` | `window_totals=[800, 900, 1000]`; rẻ nhất `(0, 800)`; vừa ngân sách `[0]` | `window_totals=[800, 900, 1000]`; rẻ nhất `(0, 800)`; vừa ngân sách `[0]` |
| Cuối tuần: `nightly=[1200, 750, 1100]`, `k=1`, `budget=800` | `window_totals=[1200, 750, 1100]`; rẻ nhất `(1, 750)`; vừa ngân sách `[1]` | `window_totals=[1200, 750, 1100]`; rẻ nhất `(1, 750)`; vừa ngân sách `[1]` |
| Cả tuần: `nightly=[800, 800, 950, 1200, 1200, 800, 750]`, `k=7`, `budget=6500` | `window_totals=[6500]`; rẻ nhất `(0, 6500)`; vừa ngân sách `[0]` | `window_totals=[6500]`; rẻ nhất `(0, 6500)`; vừa ngân sách `[0]` |
| Đêm cuối cùng: `nightly=[800, 800, 950, 1200, 1200, 800, 750]`, `k=1`, `budget=750` | `window_totals=[800, 800, 950, 1200, 1200, 800, 750]`; rẻ nhất `(6, 750)`; vừa ngân sách `[6]` | `window_totals=[800, 800, 950, 1200, 1200, 800, 750]`; rẻ nhất `(6, 750)`; vừa ngân sách `[6]` |
| Hai đêm khác giá, có hai cửa sổ cùng rẻ nhất: `nightly=[700, 1000, 800, 900]`, `k=2`, `budget=1700` | `window_totals=[1700, 1800, 1700]`; rẻ nhất `(0, 1700)` do hòa giá chọn ngày sớm; vừa ngân sách `[0, 2]` | `window_totals=[1700, 1800, 1700]`; rẻ nhất `(0, 1700)`; vừa ngân sách `[0, 2]` |
| `k` lớn hơn số đêm: `nightly=[800, 900, 1000]`, `k=4`, `budget=2500` | `window_totals=[]`; rẻ nhất `None`; vừa ngân sách `[]`; báo cáo một dòng `4 đêm: bảng giá chỉ có 3 đêm` | `window_totals=[]`; rẻ nhất `None`; vừa ngân sách `[]`; báo cáo `4 đêm: bảng giá chỉ có 3 đêm` |
| Bảng giá rỗng: `nightly=[]`, `k=3`, `budget=2500` | `window_totals=[]`; rẻ nhất `None`; vừa ngân sách `[]`; báo cáo `3 đêm: bảng giá chỉ có 0 đêm` | `window_totals=[]`; rẻ nhất `None`; vừa ngân sách `[]`; báo cáo `3 đêm: bảng giá chỉ có 0 đêm` |
| `k` không hợp lệ: `nightly=[800, 900]`, `k=0` | Các hàm phát sinh `ValueError("số đêm phải lớn hơn 0")` | Nhận đúng `ValueError: số đêm phải lớn hơn 0` |

Các bẫy được bao phủ: bằng giá chọn ngày sớm nhất; `k` lớn hơn số đêm; `k <= 0`; `k = 1`; `k = n`; bảng giá rỗng; và chỉ xét đúng số đêm trong cửa sổ.

## 6. Độ phức tạp, số phép cộng

Gọi `n` là số đêm trong bảng giá, `k` là số đêm khách muốn ở và `w = n - k + 1` là số cửa sổ nếu `1 <= k <= n`.

| Cách làm | Thời gian | Phép tính chính | Bộ nhớ |
|---|---|---|---|
| Tính lại từng cửa sổ | `O(k * w)` (xấp xỉ `O(nk)`) | Mỗi cửa sổ cộng lại k giá; các cửa sổ liền nhau lặp lại k - 1 giá | `O(1)` bộ nhớ phụ nếu chỉ tính một tổng tại một thời điểm |
| Cửa sổ trượt | `O(k + w) = O(n)` | Cộng cửa sổ đầu một lần; mỗi lần trượt chỉ một phép cộng và một phép trừ | `O(w)` cho list kết quả `window_totals`; phần bộ nhớ phụ ngoài list là `O(1)` |

Với `n = 365.000`, `k = 90.000`:

- Số cửa sổ: `365.000 - 90.000 + 1 = 275.001`.
- **Tính lại từ đầu:** nếu mỗi cửa sổ cộng k giá thì cần `275.001 * 90.000 = 24.750.090.000` lượt cộng giá. Nếu tính chính xác số phép cộng nhị phân của một phép `sum` (k - 1 phép cộng cho k phần tử), tổng là `275.001 * 89.999 = 24.749.814.999` phép cộng, xấp xỉ **24,75 tỷ phép cộng**.
- **Cửa sổ trượt:** khởi tạo cửa sổ đầu cần `89.999` phép cộng. Có `275.000` lần trượt, mỗi lần thêm một phép cộng và một phép trừ. Tổng cộng **364.999 phép cộng** và **275.000 phép trừ**. Đây là số phép tính tuyến tính theo n, thay vì hàng chục tỷ phép cộng.

`cheapest_stay` gọi `window_totals` rồi duyệt list tổng một lần để chọn ngày rẻ nhất, do đó thời gian `O(n)`. Phép so sánh dùng `<` giúp giữ ngày sớm nhất khi có nhiều kỳ nghỉ bằng giá. `stays_within` cũng gọi `window_totals` rồi duyệt các tổng để lấy ngày có tổng `<= budget`, thời gian `O(n)`. `stay_report` tạo list tổng một lần, sau đó lấy ngày rẻ nhất và các ngày vừa ngân sách từ list đó.

## 7. Kết quả kiểm tra

- `python ky_nghi_re_nhat.py`: in đúng 8 dòng của kịch bản chạy thử trong đề, bao gồm trường hợp không đủ đêm và thông báo lỗi `k = 0`.
- `pytest -q`: **6 passed**.
- Test đối chiếu 300 bộ dữ liệu ngẫu nhiên với cách cộng trực tiếp đều đạt.
- Test 365.000 đêm với `k = 90.000` hoàn thành trong giới hạn 2 giây của bộ kiểm tra.
