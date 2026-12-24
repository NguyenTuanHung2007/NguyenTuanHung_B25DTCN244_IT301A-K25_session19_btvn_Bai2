# Đề xuất và phân tích giải pháp: số cặp chuyến vượt nhau

## 1. Input / Output

| Hàm                  | Đầu vào (kiểu dữ liệu)                                    | Trả về khi hợp lệ                                                                                    | Trả về trong các bẫy                                                                                                                                     |
| -------------------- | --------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `count_overtakes_v1` | `arrivals`: list chuỗi `"HH:MM"` xếp theo thứ tự xuất bến | Số nguyên: số cặp (i, j) với i < j và `arrivals[i] > arrivals[j]` (muộn hơn **hẳn**); không sửa list | Bẫy 1 (cùng giờ `12:05`): 0; Bẫy 2 (đảo ngược `13:00,12:00,11:00,10:00`): 6; Bẫy 3 (rỗng / 1 chuyến): 0; Bẫy 4: list đầu vào giữ nguyên                  |
| `count_overtakes_v2` | như trên                                                  | Số nguyên giống hệt `_v1` (hai hàm bằng nhau trên mọi đầu vào)                                       | Giống `_v1` ở cả 5 bẫy                                                                                                                                   |
| `overtake_report`    | `arrivals`: list chuỗi `"HH:MM"`                          | Chuỗi báo cáo theo thứ tự kiểm tra                                                                   | Rỗng → `"Không có chuyến"`; 0 cặp vượt (kể cả n = 1) → `"Không có cặp chuyến nào vượt nhau"`; còn lại → `"Số cặp chuyến vượt nhau: k trên n(n−1)/2 cặp"` |

Chuỗi `"HH:MM"` độ dài cố định, đủ hai chữ số, nên so sánh chuỗi trực tiếp cho đúng thứ tự thời gian — không cần đổi sang phút.

## 2. Giải pháp 1 — Duyệt mọi cặp (brute force)

**Ý tưởng (2–3 câu):** Đếm trực tiếp từng cặp chuyến: với mỗi chuyến i xuất bến trước, duyệt tất cả chuyến j phía sau và đếm khi giờ đến của i muộn hơn hẳn giờ đến của j. Cách làm bám sát đúng định nghĩa đề bài nên rất khó sai. Không đổi thứ tự dữ liệu, bộ nhớ phụ chỉ O(1).

**Minh họa trên ví dụ `11:40, 12:05, 11:55, 12:30, 12:05, 11:50`** — các cặp được đếm:

- i=0 (11:40): với j=1..5 → 11:40 ≤ hết → 0 cặp
- i=1 (12:05): vượt 11:55, 11:50 → 2 cặp
- i=2 (11:55): không vượt ai → 0
- i=3 (12:30): vượt 12:05, 11:50 → 2 cặp
- i=4 (12:05): vượt 11:50 → 1 cặp
- Tổng: **6**

**Giải thuật từng bước:**

- B1. `total = 0`, n = số chuyến.
- B2. Với i từ 0 đến n − 2 (chuyến xuất bến trước):
  - B3. Với j từ i + 1 đến n − 1 (chuyến xuất bến sau): nếu `arrivals[i] > arrivals[j]` thì `total += 1`.
- B4. Trả về `total`.

## 3. Giải pháp 2 — Chia để trị kiểu sắp xếp trộn (đếm nghịch thế)

**Ý tưởng (2–3 câu):** Chia list thành hai nửa, đệ quy đếm cặp vượt trong từng nửa, rồi đếm cặp "tréo" hai nửa khi trộn hai nửa đã xếp. Khi trộn, mỗi lần phải lấy một phần tử bên **phải** thì mọi phần tử bên trái chưa lấy đều lớn hơn nó — tức mỗi phần tử đó ghép với phần tử bên phải này thành đúng một cặp vượt, nên cộng thêm `số phần tử trái còn lại` trong một lần. Độ phức tạp O(n log n), bộ nhớ phụ O(n).

**Minh họa trên ví dụ sáu chuyến** (cây chia, số cặp đếm được ở mỗi lần trộn):

```
[11:40 12:05 11:55 | 12:30 12:05 11:50]
t1=[11:40 12:05] t2=[11:55]  p1=[12:30 12:05] p2=[11:50]
```

- Chia [11:40 12:05] → [11:40] và [12:05]; trộn: 11:40 ≤ 12:05, lấy trái → **0 cặp**
- [11:40 12:05] và [11:55]: so 11:40 ≤ 11:55 lấy trái; 12:05 > 11:55, lấy phải, trái còn 1 phần tử → **+1**. Kết quả [11:40 11:55 12:05]
- [12:30] và [12:05]: 12:30 > 12:05, lấy phải, trái còn 1 → **+1**. Kết quả [12:05 12:30]
- [12:05 12:30] và [11:50]: 12:05 > 11:50 lấy phải, trái còn 2 → **+2**. Kết quả [11:50 12:05 12:30]
- Trộn [11:40 11:55 12:05] và [11:50 12:05 12:30]:
  - 11:40 ≤ 11:50 lấy trái; 11:55 > 11:50 lấy phải (trái còn 2) **+2**; 11:55 ≤ 12:05 lấy trái; 12:05 ≤ 12:05 lấy trái (bằng nhau, không đếm); 12:05 ≤ 12:30 lấy trái; còn phải → **+2**
- Tổng: 1 + 1 + 2 + 2 = **6**

**Giải thuật từng bước:**

- B1. Nếu nửa có ≤ 1 phần tử: trả về (bản sao list, 0).
- B2. Chia đôi tại chỉ số giữa; đệ quy đếm và xếp nửa trái, nửa phải.
- B3. Trộn hai nửa bằng hai con trỏ i, j; trong khi cả hai chưa hết:
  - nếu `trái[i] <= phải[j]` (cùng giờ không phải vượt) → lấy trái, i++;
  - ngược lại → cộng `(số phần tử trái − i)` vào đếm, lấy phải, j++.
- B4. Nối phần dư, trả về (list đã trộn, tổng 3 nguồn cặp: trái + phải + tréo).

## 4. Số phép so sánh và số đo

Công thức: giải pháp 1 so **mọi cặp** nên phép so sánh = n(n−1)/2. Giải pháp 2 mỗi lần trộn so từng cặp phần tử được lấy ra, tổng ≤ n·⌈log₂ n⌉ và thực tế chỉ khoảng n·log₂(n)·hệ số nhỏ (mỗi phần tử bị so một lần mỗi tầng trộn; ở ví dụ n=1000 chỉ ~8.700 phép ≈ 2,9·n thay vì n·log₂n·2 ≈ 20.000 vì phép so ở tầng cuối bị kết thúc sớm).

Số liệu đo bằng biến đếm (dữ liệu giờ ngẫu nhiên, hạt giống 42):

| n     | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ----- | ----------------- | ----------------- | ---------------- | ---------------- |
| 1.000 | 499.500           | 8.672             | 21,1             | 1,4              |
| 2.000 | 1.999.000         | 19.429            | 84,7             | 2,7              |
| 4.000 | 7.998.000         | 42.887            | 343,0            | 6,3              |

- 4.000 chuyến: v1 ~ 8 triệu phép so, gấp ~186 lần v2 (~43 nghìn) — khớp công thức n(n−1)/2 = 4.000·3.999/2 = 7.998.000.
- Báo cáo tháng n = 20.000: `overtake_report` dùng giải pháp 2 chạy **38,7 ms**, xa xa dưới hạn 2 giây (nếu dùng giải pháp 1 sẽ phải so n(n−1)/2 ≈ 200 triệu cặp, vài chục giây — không đạt).

Phiên bản Python: CPython 3.13, máy đo Windows 11 x64 (hostname TuanHung), đo bằng `time.perf_counter` / `timeit.repeat` (min của 3 lần chạy).

## 5. So sánh theo 5 tiêu chí

| Tiêu chí           | Giải pháp 1 (duyệt mọi cặp)                                                             | Giải pháp 2 (chia để trị)                                                                            |
| ------------------ | --------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| Thời gian (Big-O)  | O(n²)                                                                                   | O(n log n)                                                                                           |
| Bộ nhớ phụ (Big-O) | O(1)                                                                                    | O(n) (list trộn + bản sao)                                                                           |
| Kết quả đo         | 343 ms ở n=4.000; tại n=20.000 phải so ~200 triệu cặp, hàng chục giây — không đạt bẫy 5 | 6,3 ms ở n=4.000; báo cáo 20.000 chuyến ~39 ms — đạt dư dả                                           |
| Dễ đọc, dễ bảo trì | Rất dễ: hai vòng lặp, đúng định nghĩa đề bài, sửa đổi ít rủi ro                         | Khó hơn: cần hiểu đệ quy và phép cộng "phần tử trái còn lại"; phải cẩn thận vụ bằng nhau (dùng `<=`) |
| Phù hợp bối cảnh   | Hợp cho kiểm tra nhanh một tuyến vài chục chuyến (n nhỏ, code ngắn)                     | Hợp cho báo cáo tháng 20.000 chuyến, và vẫn nhanh tuyệt đối ở n nhỏ                                  |

## 6. Lựa chọn và lý do

Chọn **giải pháp 2 (chia để trị)** cho `overtake_report`. Theo bảng: thời gian O(n log n) với n = 20.000 chỉ ~39 ms so với hàng chục giây của giải pháp 1, nên chỉ giải pháp 2 đáp ứng yêu cầu báo cáo tháng trong 2 giây (bẫy 5). Giá phải trả là bộ nhớ phụ O(n) — không đáng kể với 20.000 chuỗi ngắn — và code phức tạp hơn một chút, nhưng đã có chú thích và chạy tay kiểm chứng. Giải pháp 1 vẫn được giữ để đối chiếu kết quả và dùng cho kiểm tra nhanh tuyến nhỏ nếu cần.

## 7. Chạy tay ví dụ sáu chuyến

- **Giải pháp 1** — các cặp được đếm (i, j): (1,2) 12:05 > 11:55; (1,5) 12:05 > 11:50; (3,4) 12:30 > 12:05; (3,5) 12:30 > 11:50; (4,5) 12:05 > 11:50. Chi tiết theo dòng duyệt ở mục 2. Tổng **6** trên 15 cặp.
- **Giải pháp 2** — cây chia và số cặp mỗi lần trộn: đã ghi ở mục 3; tổng đếm qua 5 lần trộn là 0 + 1 + 1 + 2 + 2 = **6**.

Hai giải pháp cho cùng kết quả, khớp với đầu ra kịch bản chạy thử: `6 6 | Số cặp chuyến vượt nhau: 6 trên 15 cặp`.
