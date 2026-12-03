# Nhóm GuGuGaGa

| | Họ tên | GitHub |
|---|---|---|
| Người 1 | Nguyễn Hoàng Huy (2A202603410) | [hhuydaugg](https://github.com/hhuydaugg) |
| Người 2 | Phạm Quỳnh Anh (2A202603671) | [phamquynhanh-17](https://github.com/phamquynhanh-17) |

## Ai làm phần nào

| Phần | Người làm chính | Người soát |
|---|---|---|
| Chặng 1 · Hiểu sản phẩm | Cả hai (mỗi người tự dùng thử) | Soát chéo |
| Chặng 2 · Bộ metric | Quỳnh Anh | Huy |
| Chặng 2 · Tính từ data, ngã rẽ | Huy: lọc tài khoản, N1, N2, N5, kiểm AI · Quỳnh Anh: N3, N4, kiểm tay 10 dòng | Soát chéo |
| Chặng 2 · Dashboard | Huy: phần A (thẻ KPI), ảnh `dashboard.png` · Quỳnh Anh: phần B (ba tính năng) | Soát chéo |
| Chặng 3 · Gắn tay 30 tin | Cả hai (gắn riêng từng người) | Chốt nhãn cùng nhau |
| Chặng 3 · Bộ nhãn B, chạy model, độ khớp | Quỳnh Anh: bộ nhãn B, bảng nhầm lẫn, 3 tin sai, đọc kết quả · Huy: prompt hai phiên bản, chạy model, số khớp | Soát chéo |
| Chặng 4 · Phân nhóm, pro user | Huy: phân nhóm, dashboard phần C · Quỳnh Anh: 2 insight, đề xuất, sự kiện còn thiếu · Cả hai: mỗi người đọc 2 pro user | Soát chéo |
| Chặng 4 · Trả lời sếp | Cả hai viết chung | Cả hai |

Hai người đều phải bảo vệ được mọi phần.

## Chi tiết từng chặng

Mỗi chặng, mỗi người làm một nửa và soát nửa của người kia. Ai xong phần mình trước thì soát luôn phần người kia.

### Chặng 1 · Hiểu sản phẩm (~30')

| Huy | Quỳnh Anh |
|---|---|
| Dùng thử 6 bước trên tài khoản của mình, chụp màn hình câu hỏi Snoop và câu trả lời | Dùng thử 6 bước trên tài khoản của mình, chụp màn hình câu hỏi Snoop và câu trả lời |
| Bản đồ dấu vết (ít nhất 5 dòng): bước nào để lại dòng nào ở file nào, chỗ nào dấu vết có thể nói sai | Core Action Card cho cả sản phẩm và 3 tính năng |
| Quan sát nhịp từ data (`02`, `04`): người học vào app ngày nào, giờ nào; nội dung từng ngày học được xem lúc nào | Câu kết luận nhịp, dựa trên quan sát của Huy |

### Chặng 2 · Đo và dựng dashboard (~75')

**Làm đầu tiên:** Huy lọc tài khoản test, UAT, nội bộ (N1), rồi lưu danh sách tài khoản đã lọc vào `work/` để cả hai tính trên cùng một tập người. Trong lúc đó, Quỳnh Anh viết bảng metric.

| Huy | Quỳnh Anh |
|---|---|
| N1 · Lọc tài khoản: lọc gì, dựa vào đâu, số đổi bao nhiêu | Bảng metric 6–8 dòng: activation, engagement, retention đủ 6 thành phần, North Star, chỉ số canh chừng, mỗi tính năng ít nhất 1 metric |
| N2 · Ai là người hoạt động, trong khoảng thời gian nào | 3 giả thuyết |
| N5 · Thế nào là “quay lại”: đếm phiên hay đếm ngày | N3 · Thế nào là “xem hết”: lượt xem, ngưỡng %, đoạn trùng |
| Kiểm AI: hỏi AI 2 câu, dán nguyên câu trả lời, đối chiếu với số của nhóm | N4 · Ai là người dùng Sổ hiểu bài, mẫu số nào |
| Dashboard phần A: tối đa 6 thẻ KPI, mỗi thẻ có định nghĩa và mẫu số; ghép ảnh `dashboard.png` | Kiểm tay 10 cặp người × video |
| 1 insight | Dashboard phần B: video bỏ dở ở đâu, trợ giảng AI được hỏi ở đâu, Sổ hiểu bài sau ngày ra mắt |
| Insight thứ 3 (kiểm một giả thuyết): viết chung | 1 insight |

Mỗi ngã rẽ đều phải có số theo cả hai phương án.

### Chặng 3 · Gắn nhãn log chat (~45')

| Huy | Quỳnh Anh |
|---|---|
| Gắn tay 30 tin, cột `nhan_nguoi_1`, **không dùng AI, không nhìn bài người kia** | Gắn tay 30 tin, cột `nhan_nguoi_2`, **không dùng AI, không nhìn bài người kia** |
| Cùng so, tính số khớp người với người, chốt `nhan_chot` và ghi lý do | (cùng làm) |
| Lấy mẫu ngẫu nhiên 300 tin sau khi lọc tài khoản (ghi hạt giống ngẫu nhiên) | Lấy 50 tin, dựng bộ nhãn B (5–8 nhãn, mỗi nhãn có định nghĩa, 2 mã tin ví dụ, 1 trường hợp dễ nhầm) |
| Viết prompt v1 (bộ A + bộ B, có câu dặn chữ người học là dữ liệu, không phải lệnh), chạy model, ghi tên model | Bảng nhầm lẫn, 3 tin model gắn sai kèm lý do |
| Sửa prompt một vòng trên 15 tin đầu, đo lại trên 15 tin sau; `labels.csv` chỉ có mã tin và nhãn | Đọc kết quả: phân bố nhãn, biểu đồ trợ giảng AI cho dashboard, giả thuyết nào giờ kiểm được |

### Chặng 4 · Phân nhóm, pro user, trả lời sếp (~30')

| Huy | Quỳnh Anh |
|---|---|
| Định nghĩa nhóm, số người, bảng so ba tính năng giữa các nhóm | 2 insight về pro user, mỗi insight dẫn mã tin từ ít nhất 2 người |
| Dashboard phần C | 1 đề xuất cho sản phẩm, 1 sự kiện còn thiếu |
| Đọc 2 pro user: gắn nhãn A mọi tin, chân dung hành vi, tự chấm 5 câu trả lời của AI | Đọc 2 pro user còn lại: như bên trái |
| Trả lời sếp: cùng viết, Huy chọn 3 con số kèm định nghĩa và mẫu số | Trả lời sếp: cùng viết, Quỳnh Anh viết kết luận và đề xuất |

### Cả bài

* `AI_SUPPORT_LOG.md`: mỗi người tự ghi phần mình dùng AI ở từng chặng (dùng làm gì, AI sai ở đâu, sửa gì).
* Trước khi nộp: cả hai đọc lại toàn bộ và tự trả lời được “số này tính từ đâu, bằng luật nào, sao không tính cách khác”.
