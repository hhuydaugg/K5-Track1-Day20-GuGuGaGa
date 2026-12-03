# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | | | | | |

**Activation:** sự kiện bắt đầu · sự kiện activation · khung thời gian

**Retention (6 thành phần):**
1. Ai:
2. Mốc bắt đầu:
3. Hành vi tính là quay lại:
4. Nhịp:
5. Kỳ đo:
6. Mẫu số:

**North Star:**  · **Chỉ báo sớm:**  · **Chỉ số canh chừng:**

## Ba giả thuyết
1. Người học … thì … nhiều hơn, vì ….
2.
3.

## Lọc tài khoản (Bước 2)
Lọc những nhóm nào, dựa vào cột hay hành vi nào, bao nhiêu tài khoản, các số chính đổi bao nhiêu:

Script: [`scripts/c2_loc_nga_re.py`](scripts/c2_loc_nga_re.py). Danh sách đã lọc dùng chung cho cả cặp: [`clean/hoc_vien.csv`](clean/hoc_vien.csv) (chỉ có mã, nhóm lớp, lý do lọc, cờ hoạt động). Người học dùng cho mọi số: `ly_do_loc` rỗng và `hoat_dong` = True, tức **588 người**.

**Lọc 79 tài khoản, 2.115 → 2.036**, dựa vào `nhom_lop`, `ngay_tao_tai_khoan` (`01`) và hành vi:

| Nhóm | Số tài khoản | Vì sao lọc |
|---|---:|---|
| `dev` | 5 | Đội phát triển. 2 tài khoản `dev` nằm trong nhóm dùng nhiều nhất cả app: 128 và 75 dòng ở `02` (đăng nhập, mở phiên, mở màn), 81 và 53 tin chat. |
| `labcoach-k3` | 21 | Coach, không phải người học. Không có dấu vết nào. |
| `(không ghi)` | 53 | Không thuộc lớp nào. 47 tài khoản tạo 15/09, ngoài hai đợt nhập danh sách lớp (10/09, 05/11). 5 tài khoản tạo lẻ đúng ngày bắt đầu dùng (13/10, 17/11 là ngày ra mắt Sổ hiểu bài, 26/11, 29/11) và chỉ hoạt động 1–2 ngày; một tài khoản chỉ dùng 3 phút. Chỉ 9 tài khoản có dấu vết. |

**Đã kiểm thêm theo hành vi, không lọc:**
* Hai tài khoản dùng nhiều nhất trong lớp thật (`HV34D7BF`: 51 lần mở phiên trong 17 ngày; `HV0C9965`: 72 tin chat, phần lớn do bôi đen slide) có hành vi như người học chăm, nên giữ.
* 48 tin có dấu hiệu thử hệ thống (hỏi model gì, đòi bỏ qua hướng dẫn…) nằm rải trong lớp thật (AI20K Level 3-4: 32, 3A: 14, 3B: 2). Đó là học viên thử AI, không phải tài khoản test, nên xử lý ở Chặng 3 bằng nhãn `ngoai_bai`.

**Các số chính đổi bao nhiêu** (người hoạt động tính theo N2 đã chọn, trong 07/10–30/11):

| Cách lọc | Tài khoản | Người hoạt động | Tin chat | Người tự viết ≥1 tin / người hoạt động |
|---|---:|---:|---:|---:|
| Không lọc | 2.115 | 598 | 1.729 | 180 (30,1%) |
| Chỉ bỏ `dev` | 2.110 | 595 | 1.656 | 178 (29,9%) |
| Bỏ `dev`, `labcoach-k3` | 2.089 | 595 | 1.656 | 178 (29,9%) |
| **Bỏ `dev`, `labcoach-k3`, `(không ghi)` (chọn)** | **2.036** | **588** | **1.636** | **175 (29,8%)** |

Riêng nhóm `dev` gửi 73 tin chat (4% số tin trong khoảng đo) dù chỉ có 2 tài khoản dùng nhiều.

**Tài khoản có sẵn nhưng chưa từng dùng:** 1.429 trên 2.115 tài khoản (67,6%) không có dấu vết nào ở file nào. Sau lọc, tỷ lệ hoạt động theo nhóm lớp chênh rất xa: AI20K Level 3-4 487/721 (67,5%), AI20K Level 2 17/362 (4,7%), 3A 44/329 (13,4%), 3B 40/328 (12,2%), 2A và 2B 0/148. Nếu chia cho mọi tài khoản thay vì người hoạt động, mọi tỷ lệ bị kéo xuống khoảng 3,5 lần: cùng 175 người tự viết tin, chia 2.036 tài khoản ra 8,6%, chia 588 người hoạt động ra 29,8%.

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ `dev`, `labcoach-k3` và `(không ghi)` | 2.036 tài khoản · 588 người hoạt động · 1.636 tin chat | Chỉ bỏ `dev`, nhóm có tên lộ rõ | 2.110 tài khoản · 595 người hoạt động · 1.656 tin chat | `(không ghi)` không thuộc lớp nào nên không so được với khoá nào; 5 tài khoản tạo lẻ đúng ngày dùng và chỉ hoạt động 1–2 ngày, giống tài khoản thử. Hai cách chỉ chênh 7 người và 20 tin, nên chọn cách chặt hơn: kết luận không phụ thuộc nhóm không rõ này. |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | Có ít nhất một hành động ở `02`, `04`, `05`, `07`, `08` trong **07/10–30/11**, khoảng mà mọi file chính (`02`, `04`, `05`, `06`) đều đang ghi | 588 người | Có bất kỳ dấu vết nào ở bất kỳ file nào (kể cả `06`), trên toàn bộ data 10/09–30/11 | 674 người | `04` chỉ ghi từ 06/10 và `06` từ 07/10. Tính trên toàn bộ data thì 86 người chỉ hoạt động trước 07/10 (phần lớn khoá K4, lớp 3A, 3B) vào mẫu số mà không thể có dấu vết video, nên mọi tỷ lệ về video và bạn học AI bị kéo xuống. Bỏ `06` vì lời bạn học AI tự hiện ra, người học không làm gì (trên thực tế không ai chỉ có dòng ở `06`). Không ai hoạt động mà không có dòng nào ở `02`. Cái giá: số trên dashboard gần như không nói về khoá K4 tháng 9. |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | | | | | |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | | | | | |
| N5 | Thế nào là quay lại | Đếm **số ngày** có hành động; quay lại = có hành động ở ≥2 ngày khác nhau | 398 / 588 = 67,7% (trung vị 2 ngày) | Đếm **số phiên** (`session_started`); quay lại = ≥2 phiên | 326 / 588 = 55,4% (trung vị 2 phiên) | Phiên đếm sai theo cả hai chiều: 16 người hoạt động không có `session_started` nào, 22 người có ≥2 phiên nhưng tất cả trong cùng một ngày, còn tab mở cả tuần chỉ tính 1 phiên. Nhịp đi theo buổi học (Chặng 1), nên đơn vị ngày gần với “quay lại học” hơn phiên. Tham khảo theo tuần: 311 / 588 = 52,9% có hành động ở ≥2 tuần; kỳ đo của retention lấy theo bảng metric. |

## Kiểm tay 10 cặp người × video (Bước 4)
Khớp … / 10. Những trường hợp lệch và vì sao:

## Đối chiếu với AI (Bước 4)

**Cách hỏi:** giao cho một phiên Claude Sonnet mới (qua Claude Code, không dùng data để huấn luyện) đúng 8 file CSV và hai câu hỏi dưới đây. Phiên này không được đọc đề, mô tả data hay bài làm của nhóm, giống người dùng dán data vào chatbot rồi hỏi. Câu trả lời nguyên văn:

> **1. Xem hết video: khoảng 32% (219/686 người học có hoạt động)**
> - "Xem hết" tôi tính khi một video có sự kiện `video_ended`, hoặc phần đã xem (gộp các đoạn không trùng nhau) đạt từ 90% độ dài video trở lên. Người học tính là xem hết nếu có ít nhất 1 video như vậy.
> - 686 là số người học có hoạt động: xuất hiện trong phiên app, log video hoặc chat với trợ giảng. Trong số 2.115 tài khoản, 1.429 người không có dấu vết gì.
> - Tính theo mẫu khác thì ra số khác:
>   - Trên toàn bộ 2.115 tài khoản: 10,4%.
>   - Trên 594 người có mở video: 36,9%.
>   - Tính theo lượt (5.063 cặp người–video): 42,6% lượt xem được xem hết.
> - Đổi ngưỡng 90% thành 80% hoặc 95% thì kết quả chỉ lệch khoảng 1 điểm phần trăm, nên ngưỡng không phải điểm nhạy.
>
> **2. Dùng trợ giảng AI: khoảng 44% (299/686 người học có hoạt động)**
> - "Dùng" tôi tính khi người học có ít nhất 1 tin trong `05_tutor_chat.csv`: hỏi, @nhắc agent hoặc trả lời trong thảo luận. Đó là 299 người, gồm 290 người từng đặt câu hỏi trực tiếp.
> - Tính trên toàn bộ 2.115 tài khoản thì là 14,1%.
> - Các tin AI tự gửi trong `06_ai_classmate_messages.csv` tôi không tính là "dùng", vì chúng không do người học chủ động.
> - Con số này gộp cả 5 agent (Snoop, Ducky, Naveen, Cụt, Dino). Snoop chiếm đại đa số lượt hỏi.
>
> Cả hai câu đều phụ thuộc vào mẫu số. Khoảng 2/3 tài khoản chưa từng hoạt động, nên số trên toàn bộ tài khoản (10,4% và 14,1%) thấp hơn nhiều. Tôi nghiêng về tính trên người học có hoạt động.
>
> Trong cột lớp có vài giá trị trông như tài khoản thử, ví dụ `dev` (5 tài khoản), `labcoach-k3` (21) và "(không ghi)" (53). Tôi không loại các tài khoản này. Ảnh hưởng đến kết quả nhiều khả năng nhỏ, nhưng tôi chưa kiểm tra.

**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên): mục 1 ở khung trên, **khoảng 32% (219/686)**.
- Số của chúng tôi: chờ luật “xem hết” ở ngã rẽ N3 (Quỳnh Anh).
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào: đã thấy bốn chỗ AI tính khác luật của nhóm, số cụ thể điền sau khi có N3.
  * AI tính “xem hết” cả khi chỉ có `video_ended`. Ở Chặng 1, 44 lần `video_ended` sinh ra ngay sau khi người học tua tới gần cuối.
  * Người học chỉ cần xem hết 1 video là được tính, dù khoá có hàng chục video.
  * Mẫu số 686 gồm cả 92 người chưa từng mở video (594 người có mở).
  * AI chưa lọc tài khoản và tính trên toàn bộ thời gian, trong khi file video chỉ ghi từ 06/10.

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI: mục 2 ở khung trên, **khoảng 44% (299/686)**.
- Số của chúng tôi: **175 / 588 = 29,8%**: người hoạt động (N1, N2) có ít nhất một tin **tự viết** gửi AI trong 07/10–30/11, đã bỏ tin app tự điền khi bấm nút. Cùng câu hỏi, đổi tử số hoặc mẫu số thì ra: 34,9% nếu tính cả tin bấm nút (205 / 588); 8,6% nếu chia mọi tài khoản sau lọc (175 / 2.036); 14,1% nếu không lọc, tính cả tin bấm nút, mọi thời gian, chia toàn bộ 2.115 tài khoản (299 / 2.115).
- Khác ở đâu, vì sao: đi từ cách tính của AI tới cách của nhóm, mỗi lần đổi một luật:

  | Bước | Tử số / mẫu số | Tỷ lệ |
  |---|---:|---:|
  | Cách của AI: mọi tin ở `05`, mọi thời gian, không lọc / có dấu vết ở `02`, `04`, `05` | 299 / 686 | 43,6% |
  | + Lọc tài khoản (N1) | 291 / 674 | 43,2% |
  | + Chỉ tính 07/10–30/11 và người hoạt động theo N2 | 205 / 588 | 34,9% |
  | + Chỉ tính tin tự viết, bỏ tin app tự điền khi bấm nút (chọn) | 175 / 588 | **29,8%** |

  Phần chênh lớn nhất (8,3 điểm) đến từ khoảng thời gian: AI tính cả tin chat từ 16/09, khi khoá K4 (lớp 3A, 3B) còn đang học. Phần chênh thứ hai (5,1 điểm) là tin bấm nút: 24% số tin chat do app tự điền khi người học bôi đen slide hoặc bấm “Vì sao mình chọn sai câu này?”. Người chỉ bấm nút chưa phải người “dùng trợ giảng AI” theo nghĩa chủ động hỏi. Lọc tài khoản chỉ đổi 0,4 điểm, đúng như AI đoán là “ảnh hưởng nhỏ”, nhưng AI không kiểm.

  **Bên nào đúng hơn:** số của nhóm, theo hai tiêu chí. (1) Tử số và mẫu số cùng một nhóm người, cùng khoảng thời gian, khớp khoảng các file video và bạn học AI có ghi. (2) “Dùng” phải là người học chủ động, không phải câu app tự điền. AI làm tốt một việc: tự chỉ ra rằng đổi mẫu số thì số đổi (14,1% so với 44%). Nhưng AI bỏ sót hai ngã rẽ lớn hơn là khoảng thời gian và tin bấm nút.

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** link Sheets hoặc Looker Studio (quyền xem), hoặc file trong `dashboard/`

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| | | | | |

### B. Theo tính năng
- **Video:**
- **Trợ giảng AI:**
- **Sổ hiểu bài:**

### C. Phân nhóm người dùng (điền ở Chặng 4)

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?
