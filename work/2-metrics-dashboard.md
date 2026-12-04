# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **Số người học hoàn thành bài giảng thực chất hàng tuần** *(North Star)* | Số người học thật (đã lọc theo N1) hoàn thành thực chất ≥ 1 video trong tuần: tổng độ dài các đoạn duy nhất đã phát / `do_dai_giay` ≥ 80% và không tua bỏ câu hỏi giữa video. | `01_learners.csv` (`ma_hv`, `nhom_lop`), `03_videos.csv` (`video`, `do_dai_giay`), `04_video_events.csv` (`ma_hv`, `thoi_diem_vn`, `video`, `cac_doan_da_xem`, `tua_qua_cau_hoi`), khung từ `07/10–30/11/2026`. | **Outcome** *(proxy sát Core Action)* | Phản ánh trực tiếp giá trị "học xong bài mới trước buổi lớp" theo nhịp tuần; tránh bị thổi phồng bởi lượt mở video rồi thoát hay tua thẳng tới `video_ended`. |
| 2 | **Tỷ lệ kích hoạt trong 7 ngày đầu** *(Activation · Chỉ báo sớm)* | % người học thật hoàn thành thực chất ≥ 1 video (theo luật N3) trong vòng 7 ngày kể từ ngày lần đầu phát sinh hoạt động trong app (xét cohort bắt đầu từ `07/10` đến `23/11` để đủ cửa sổ 7 ngày). | `02_app_sessions.csv` (`ma_hv`, `thoi_diem_vn`), `03_videos.csv` (`video`, `do_dai_giay`), `04_video_events.csv` (`ma_hv`, `thoi_diem_vn`, `video`, `cac_doan_da_xem`). | **Outcome** | Đo được sớm người học mới có thực sự vượt qua bước làm quen để chạm tới giá trị cốt lõi ngay tuần đầu hay không; không dùng `ngay_tao_tai_khoan` vì tài khoản được nhập hàng loạt (`10/09`, `05/11`). |
| 3 | **Tỷ lệ giữ chân theo tuần (Tuần +1, Tuần +2)** *(Retention)* | % người học thật ở cohort Tuần 0 (đủ cửa sổ quan sát tới hết kỳ đo) quay lại thực hiện ≥ 1 hành vi học (phát video, nhắn AI tự viết, hoặc viết/ôn Sổ hiểu bài) ở Tuần +1 và Tuần +2. | `01_learners.csv` (`ma_hv`), `04_video_events.csv`, `05_tutor_chat.csv`, `07_notebook_entries.csv`, `08_notebook_events.csv` (`ma_hv`, `thoi_diem_vn`, `cau_hoc_vien_viet`). | **Outcome** | Khớp với nhịp tự nhiên của Preclass ở Chặng 1 (81,9% tuần hoạt động chỉ vào 1–2 ngày/tuần theo lịch buổi lớp), đo đúng việc người học có tiếp tục quay lại chuẩn bị bài cho các buổi sau không. |
| 4 | **Tỷ lệ hoàn thành video thực chất** *(Xem video · Engagement độ sâu)* | % cặp `người học × video` đạt ngưỡng phát thực chất ≥ 80% thời lượng (gộp các đoạn xem trùng, tính trên 124/130 video có `do_dai_giay`) trên tổng số cặp `người học × video` đã mở (`video_opened`). | `03_videos.csv` (`video`, `do_dai_giay`), `04_video_events.csv` (`ma_hv`, `video`, `su_kien`, `cac_doan_da_xem`). | **Outcome** *(proxy)* | Đo trực tiếp chất lượng tiêu thụ bài giảng của tính năng Xem video; loại trừ hiện tượng cộng lặp đoạn tua lại vượt 100% và hiện tượng tua thẳng cuối video. |
| 5 | **Tỷ lệ người học chủ động tương tác AI** *(Trợ giảng AI · Engagement tần suất & độ rộng)* | % người học hoạt động (N1, N2 trong `07/10–30/11`) có ≥ 1 tin nhắn **tự viết** hỏi Snoop hoặc trả lời bạn học AI (loại trừ 2 mẫu câu app tự điền khi bấm nút: *"giải thích giúp mình đoạn này…"* và *"Vì sao mình chọn sai câu này?"*). | `05_tutor_chat.csv` (`ma_hv`, `thoi_diem_vn`, `kenh`, `kieu`, `cau_hoc_vien_viet`), mẫu số từ N2 (`588` người). | **Output** *(độ sâu thật đo thêm qua nhãn `hoi_sau`, `neu_y_rieng` ở Chặng 3)* | Tránh nhầm lẫn giữa việc người học chủ động suy nghĩ đặt câu hỏi với thao tác bấm nút gợi ý sẵn (`bam_nut`, chiếm ~24% log chat). |
| 6 | **Tỷ lệ viết & chỉnh sửa Sổ hiểu bài** *(Sổ hiểu bài · Engagement độ sâu)* | (a) % người học hoạt động **từ `17/11/2026`** (ngày sổ ra mắt) có viết ≥ 1 ý chính; và (b) % người đã viết có bấm nhờ Snoop nhận xét ≥ 2 lần hoặc hoàn thành ôn tập (`che_do = on_tap`). | `07_notebook_entries.csv` (`ma_hv`, `che_do`, `so_lan_nho_nhan_xet`), `08_notebook_events.csv` (`ma_hv`, `thoi_diem_vn`, `su_kien`), mẫu số người hoạt động từ `17/11` (`314` người). | **Outcome** *(riêng lượt mở tab `so_hieu_bai_opened` là output)* | Đảm bảo mẫu số công bằng cho tính năng mới ra mắt `17/11`, đồng thời tách người chỉ mở xem tab sổ khỏi người thật sự tự diễn đạt lại ý chính và sửa theo phản hồi. |
| 7 | **Tỷ lệ người học dùng đa tính năng** *(Engagement độ rộng)* | % người học hoạt động dùng thực chất ≥ 2 tính năng: (a) xem video + nhắn AI tự viết (tính từ `07/10`), và (b) cả 3 tính năng (tính riêng từ `17/11`). | `04_video_events.csv`, `05_tutor_chat.csv`, `07_notebook_entries.csv` (`ma_hv`, `thoi_diem_vn`, `cau_hoc_vien_viet`). | **Output** | Kiểm tra xem người học chỉ xem video đơn thuần hay đã kết hợp các công cụ AI và ghi chú để hiểu bài sâu hơn. |
| 8 | **Tỷ lệ xem nền / tua bỏ câu hỏi & Độ trễ phản hồi AI** *(Chỉ số canh chừng / Guardrail)* | (a) % dòng `video_segments_flushed` có `so_lan_chuyen_tab > 0` hoặc `ly_do_ghi = hidden` + số lượt `tua_qua_cau_hoi = 1`; (b) Trung vị & P90 thời gian AI trả lời (`do_tre_ms`, có từ `23/09`). | `04_video_events.csv` (`su_kien`, `so_lan_chuyen_tab`, `ly_do_ghi`, `tua_qua_cau_hoi`), `05_tutor_chat.csv` (`thoi_diem_vn`, `do_tre_ms`). | **Output** *(Guardrail)* | Canh chừng rủi ro "gian lận/ảo" khi đẩy North Star (bật video chạy nền ở tab khác, tua vượt câu hỏi giữa video) và độ trễ hệ thống AI tăng khi lượng hỏi tăng (`do_tre_ms` có 1.729 dòng hợp lệ, trung vị ~2,4s, P90 ~4,75s; không dùng `lan_hoi_thu_ve_cung_cau` vì trống 1.994/2.213 dòng). |

**Activation:**
- **Sự kiện bắt đầu:** Ngày đầu tiên người học thật (đã lọc N1) phát sinh hoạt động trong `02`, `04`, `05`, `07`, `08` kể từ `07/10/2026` *(không dùng `ngay_tao_tai_khoan` vì hơn 2.000 tài khoản được nhập hàng loạt vào `10/09` và `05/11`)*.
- **Sự kiện activation:** Lần đầu tiên người học hoàn thành thực chất ≥ 1 video theo luật N3 (tổng độ dài đoạn duy nhất đã phát / `do_dai_giay` ≥ 80%).
- **Khung thời gian:** Trong vòng **7 ngày** kể từ ngày bắt đầu *(xét nhóm bắt đầu trước `23/11/2026` để đảm bảo đủ cửa sổ 7 ngày trước mốc chốt data `30/11`)*.

**Retention (6 thành phần):**
1. **Ai:** Người học thật (đã lọc tài khoản test, UAT, nội bộ, hỗ trợ theo N1) có hoạt động học đầu tiên trong `07/10–30/11/2026` và đủ cửa sổ quan sát tới hết kỳ đo (bắt đầu trước `23/11` cho Tuần +1, trước `16/11` cho Tuần +2).
2. **Mốc bắt đầu:** Tuần 0 = tuần lịch đầu tiên người học có hoạt động học thực tế trên app *(hoặc tuần đạt Activation)*.
3. **Hành vi tính là quay lại:** Thực hiện ít nhất 1 hành vi học (phát video ở `04`, gửi tin nhắn tự viết ở `05`, hoặc viết/ôn Sổ hiểu bài ở `07`/`08`) trong kỳ đo; không chỉ đăng nhập rồi thoát.
4. **Nhịp:** Theo **tuần** *(khớp kết luận nhịp Chặng 1: đa số người học quay lại 1–2 ngày/tuần gắn với lịch buổi học, không phải hằng ngày)*.
5. **Kỳ đo:** Tuần +1 (7–13 ngày sau tuần bắt đầu) và Tuần +2 (14–20 ngày sau tuần bắt đầu).
6. **Mẫu số:** Tổng số người học thật thuộc cùng cohort Tuần 0 đủ cửa sổ thời gian tới hết kỳ đo (cùng tập người và cùng khoảng thời gian với tử số).

**North Star:** Số người học hoàn thành bài giảng thực chất hàng tuần *(phản ánh giá trị hiểu bài trước lớp)* · **Chỉ báo sớm:** Tỷ lệ kích hoạt trong 7 ngày đầu *(nhích lên trước Retention và North Star)* · **Chỉ số canh chừng:** Tỷ lệ phiên video chạy nền/chuyển tab (`so_lan_chuyen_tab > 0` hoặc `ly_do_ghi = hidden`), số lượt `tua_qua_cau_hoi = 1`, và độ trễ AI (`do_tre_ms` trung vị / P90). Nếu đội sản phẩm cố ép tăng North Star bằng cách cắt ngắn video hoặc tắt câu hỏi chặn, chỉ số canh chừng sẽ lộ ngay hành vi xem đối phó hoặc chất lượng giảm.

## Ba giả thuyết
1. Người học **có chủ động nhắn tin tự viết với trợ giảng AI (hoặc trả lời bạn học AI)** thì **có tỷ lệ hoàn thành video thực chất và tỷ lệ quay lại theo tuần cao hơn** nhóm chỉ xem video, vì việc gỡ vướng ngay tại thời điểm gặp khó giúp họ không bỏ dở bài *(kiểm sơ bộ ở Chặng 2 và kiểm sâu ở Chặng 4)*.
2. Người học **thường xuyên bỏ dở video ở chính các mốc thời gian có nhiều tin nhắn hỏi AI dồn lại** (`vi_tri_trong_video_giay`), vì đó là các đoạn kiến thức khó hoặc trình bày chưa rõ gây vướng mắc dẫn tới rơi rụng *(kiểm ở Dashboard phần B)*.
3. Người học **nhắn tin nhiều cho AI không đồng nghĩa với học sâu**: phần lớn lượt tương tác vẫn là bị động (`bam_nut`, `dap_ngan`) hoặc hỏi lại kiến thức cơ bản (`tu_hoi`), chỉ số ít thật sự hỏi đào sâu (`hoi_sau`) hay nêu lập luận riêng (`neu_y_rieng`), vì nút gợi ý sẵn tạo ra nhiều tương tác bề mặt *(kiểm ở Chặng 3 & Chặng 4)*.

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
| N3 | Thế nào là xem hết (và một lượt xem là gì) | **1 lượt xem = 1 cặp `người × video`** (4.930 cặp có `do_dai_giay` hợp lệ). **Xem hết = tổng các đoạn duy nhất đã phát (`cac_doan_da_xem`, gộp đoạn trùng) / `do_dai_giay` ≥ 80%** | **2.095 / 4.930 cặp (42,5%)** · **208 / 588 người hoạt động (35,4%)** · 208 / 583 người có log video (35,7%) | (1) Dựa vào sự kiện `video_ended` theo cặp; hoặc (2) Đếm theo từng lần mở `video_opened` (`video_ended / video_opened`) | (1) `1.977 / 4.930` cặp (**40,1%**) · `210 / 588` người (**35,7%**); (2) `2.225 / 9.655` lượt mở (**23,0%**) | Tính theo cặp `người × video` tránh phạt người học xem ngắt nhiều lần mới hết 1 bài (`video_ended / video_opened` kéo tụt xuống 23,0%). Gộp đoạn trùng xử lý **948 cặp** bị vượt >100% nếu cộng thẳng (nếu không gộp ra 43,4%). Bỏ `video_ended` thuần túy vì có **87 cặp** có `video_ended` nhưng chỉ xem `<80%` (do tua cuối), ngược lại **205 cặp** đã phát `≥80%` nhưng chưa kích hoạt `video_ended`. Ngưỡng 80% ổn định (đổi lên 90% chỉ giảm 1,3 điểm % xuống 41,2% cặp / 33,3% người). |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | **Viết ≥ 1 ý chính** trong `07_notebook_entries.csv`; mẫu số là **người hoạt động từ ngày sổ ra mắt (17/11–30/11)** | **25 / 314 người (8,0%)** · Trong đó **16 / 25 người (64,0%)** nhờ Snoop nhận xét ≥ 2 lần | (1) Chỉ cần mở tab (`so_hieu_bai_opened` ở `08`) trên 314 người; hoặc (2) Viết ≥ 1 ý chia cho toàn bộ 588 người hoạt động / 2.036 tài khoản | (1) `113 / 314` (**36,0%**); (2) `25 / 588` (**4,3%**) hoặc `25 / 2.036` (**1,2%**) | Sổ hiểu bài ra mắt `17/11`, nên chia cho 588 người cả giai đoạn `07/10–30/11` là bất công với tính năng mới (kéo tỷ lệ xuống gần nửa). Mở tab chỉ là xem giao diện (36,0% mở nhưng chỉ 22,1% người mở chuyển sang viết thật); viết ≥ 1 ý mới phản ánh đúng Core Action của Sổ hiểu bài. |
| N5 | Thế nào là quay lại | Đếm **số ngày** có hành động; quay lại = có hành động ở ≥2 ngày khác nhau | 398 / 588 = 67,7% (trung vị 2 ngày) | Đếm **số phiên** (`session_started`); quay lại = ≥2 phiên | 326 / 588 = 55,4% (trung vị 2 phiên) | Phiên đếm sai theo cả hai chiều: 16 người hoạt động không có `session_started` nào, 22 người có ≥2 phiên nhưng tất cả trong cùng một ngày, còn tab mở cả tuần chỉ tính 1 phiên. Nhịp đi theo buổi học (Chặng 1), nên đơn vị ngày gần với “quay lại học” hơn phiên. Tham khảo theo tuần: 311 / 588 = 52,9% có hành động ở ≥2 tuần; kỳ đo của retention lấy theo bảng metric. |

## Kiểm tay 10 cặp người × video (Bước 4)
Script: [`scripts/c2_quynhanh.py`](scripts/c2_quynhanh.py) (chọn ngẫu nhiên 10 cặp `người × video` trong 4.930 cặp hợp lệ trên tập sạch N1+N2, `seed = 20`). **Khớp 8 / 10.**

| # | Cặp `ma_hv × video` | Độ dài | Log thực tế đọc tay trong `04_video_events.csv` | Đọc tay | Luật N3 (gộp ≥ 80%) | Khớp? |
|---:|---|---:|---|---|---|---|
| 1 | `HVCBC3F2 × d02-r2-v05` | 224s | Chỉ có 1 dòng `video_opened` (`0s`), không có `flushed`. | Chưa xem | Chưa xem (0,0%) | Khớp |
| 2 | `HV539DFD × d09-r2-v01` | 262s | Mở `08:45:15`, chuyển tab rồi mở lại và xem lần lượt `0–113–185,6–211,8–262,2s` kết thúc `08:54:40` (tổng thời gian thực 565s ở tốc độ `1.0x`), có `video_ended`. | Xem hết | Xem hết (100,0%) | Khớp |
| 3 | `HVFA75C6 × d05-r2-v02` | 220s | Mở `19:52:26`, `pause` ở `174s`, kết thúc `19:56:10` (224s thực ở tốc độ `1.0x`), có `video_ended`. | Xem hết | Xem hết (100,0%) | Khớp |
| 4 | `HVFAD227 × d03-r2-v06` | 191s | Lần 1 (`17:32:46→17:33:19`, **33s thực** ở tốc độ `1.0x`) có 2 lần tua (`34,6→47,4` và `102,8→116,2`) nhưng `cac_doan_da_xem` vẫn ghi tới 178,1s. Lần 2 mở lại tua thẳng `9,1→82,7` tới hết trong 9s. | **Chưa xem hết thực chất** | Xem hết (93,3%) | **Lệch** |
| 5 | `HV4F0E3E × d07-r2-v01` | 309s | 2 dòng `video_opened` cách nhau 14s, không phát sinh `flushed`. | Chưa xem | Chưa xem (0,0%) | Khớp |
| 6 | `HVDD0F67 × d01-r1-v02` | 370s | 1 dòng `video_opened`, không có `flushed`. | Chưa xem | Chưa xem (0,0%) | Khớp |
| 7 | `HV2FBEA3 × d15-r1-v03` | 136s | Mở `16:32:22`, `pause` lúc `16:33:30` (`0–87,4s`, hợp lý ~68s), nhưng chỉ **7 giây sau** (`16:33:37`, tốc độ `1.0x`) đã flush tiếp `87,4–136,1s` (`48,7s` trong 7s thực) và bắn `video_ended`. | **Chưa xem hết thực chất** | Xem hết (100,0%) | **Lệch** |
| 8 | `HVD29C27 × d27-r1-v03` | 649s | Mở từ `357,9s`, tua tới `455,2s`, phát `455,2–649s` (193,8s) và bắn `video_ended`; hôm sau mở lại `0s` rồi thoát. | Chưa xem hết | Chưa xem hết (29,9%) | **Khớp** *(bắt đúng `video_ended` giả)* |
| 9 | `HVFE6ABE × d10-r2-v04` | 217s | Mở `22:36:45`, xem liên tục `0–3,9–171,7–210,7–216,8s` tới `22:40:57` (252s thực ở tốc độ `1.0x`), có `video_ended`. | Xem hết | Xem hết (100,0%) | Khớp |
| 10 | `HV4CB043 × d01-r1-v01` | 344s | 1 dòng `video_opened`, không có `flushed`. | Chưa xem | Chưa xem (0,0%) | Khớp |

**Phát hiện từ 2 ca lệch (cặp 4 & cặp 7):** Luật N3 xử lý tốt các ca tua có `video_seeked` hoặc `video_ended` giả (như cặp 8), nhưng ở 2 ca lệch, đồng hồ thực giữa hai sự kiện (`33s` cho 178s ở cặp 4; `7s` cho 48,7s ở cặp 7) ngắn hơn nhiều lần độ dài đoạn trình phát báo đã phát dù `toc_do_phat = 1.0`. Đây là giới hạn ghi log của trình phát (hoặc tua không phát sinh `video_seeked`) mà luật gộp đoạn theo `cac_doan_da_xem` chưa tự phát hiện được nếu không đối chiếu thêm thời gian thực giữa các lần `flushed`.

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
- Câu trả lời của AI (dán nguyên): mục 1 ở khung trên, **khoảng 32% (219/686)** trên người hoạt động (`42,6%` tính theo cặp `người–video`).
- Số của chúng tôi: **208 / 588 = 35,4%** người hoạt động (N1, N2) có ít nhất 1 video đạt ngưỡng N3 (gộp đoạn duy nhất ≥ 80% độ dài); hoặc **208 / 583 = 35,7%** nếu tính trên người có log video; và **2.095 / 4.930 = 42,5%** nếu tính theo cặp `người × video`.
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào: đi từ cách tính của AI tới luật N3 của nhóm, từng bước tách ra như sau:

  | Bước | Tử số / mẫu số (người có ≥1 video xong) | Tỷ lệ |
  |---|---:|---:|
  | Cách của AI: `video_ended` OR `≥90%`, không lọc, mọi thời gian / có dấu vết ở `02`, `04`, `05` | 219 / 686 | 31,9% |
  | + Lọc tài khoản (N1) | 215 / 674 | 31,9% |
  | + Chỉ tính `07/10–30/11` và người hoạt động theo N2 | 215 / 588 | 36,6% |
  | + Áp dụng luật N3: gộp đoạn ≥ 80%, bỏ các ca chỉ dựa `video_ended` (chọn) | 208 / 588 | **35,4%** |

  **Vì sao khác:** Chênh lớn nhất (+4,7 điểm %) đến từ **khoảng thời gian và mẫu số**: AI giữ cả 86 người chỉ hoạt động trước `07/10` (khi file `04` hầu như chưa ghi hoặc mới ghi từ `06/10`) vào mẫu số 686, kéo tỷ lệ xuống. Tiếp theo, khi bỏ điều kiện `video_ended` thuần túy để dùng độ phủ thực chất ≥ 80%, số người giảm từ 215 xuống 208 (loại 7 người chỉ có `video_ended` do tua cuối như cặp 8 ở kiểm tay). Lưu ý thêm: AI chỉ tính người học "xem hết" khi có **≥ 1 video** xong trong khi mỗi khoá có tới 130 video — tỷ lệ theo cặp `người × video` (`42,5%`) phản ánh sát hơn mức hoàn thành từng bài.
  **Bên nào đúng hơn:** Số của nhóm đúng hơn vì (1) đồng bộ tử số và mẫu số cùng tập người sạch trong đúng khoảng file `04` hoạt động (`07/10–30/11`), và (2) không công nhận các lần `video_ended` giả do tua tới cuối video.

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

**Ảnh dashboard:** [`dashboard/dashboard.png`](dashboard/dashboard.png) · **Nguồn:** bảng đã tổng hợp trong [`dashboard/data_phan_a/`](dashboard/data_phan_a/) và [`dashboard/data_phan_b/`](dashboard/data_phan_b/), dựng lại bằng [`scripts/c2_dashboard_a.py`](scripts/c2_dashboard_a.py) (phần A, ghép ảnh) và [`scripts/c2_quynhanh.py`](scripts/c2_quynhanh.py) (phần B)

### A. Tổng quan (tối đa 6 thẻ)

Mọi thẻ dùng 588 người hoạt động sau lọc, khoảng 07/10–30/11 và luật “xem hết” N3. Script tự kiểm lại N3 ra đúng 2.095/4.930 cặp như của Quỳnh Anh.

| Thẻ | Con số (so với gì) | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| North Star · người xem xong ≥1 video mỗi tuần | **57 người** tuần 23–29/11, giảm từ 95 người (16–22/11) và 122 người (09–15/11, đỉnh) | Số người có ≥1 video đạt N3 trong tuần, tính vào tuần mà phần đã phát lần đầu chạm 80% | 588 người hoạt động; đếm người, không đếm lượt | Outcome |
| Activation · xem xong video trong 7 ngày đầu | **31,7%** · lớp Level 3-4 35,8% (155/433), các lớp khác 14,0% (14/100) | Trong 7 ngày kể từ hành động đầu tiên trong app, có ≥1 video đạt N3 | 533 người bắt đầu 07/10–23/11 (đủ 7 ngày để quan sát) | Outcome |
| Retention · quay lại học ở tuần +1 | **30,0%** (159/530) · tuần +2 còn 17,0% (86/506) | Có hành vi học (phát video, tin tự viết, viết hoặc ôn sổ) ở tuần ngay sau tuần bắt đầu | 530 người bắt đầu đến hết 22/11 (tuần +2: 506 người bắt đầu đến hết 15/11) | Outcome |
| Xem video · cặp người × video xem xong | **42,5%** (2.095/4.930) · lớp Level 3-4 45,4%, các lớp khác 8,3% | Cặp người × video đạt N3, chia cho mọi cặp đã mở video | 4.930 cặp người × video | Outcome (gần đúng: phát đủ chưa chắc đã hiểu) |
| Trợ giảng AI · người tự viết câu hỏi | **29,8%** (175/588) · 07/10–16/11 22,6% (116/514), 17–30/11 25,8% (81/314) | Có ≥1 tin tự gõ cho Snoop hoặc bạn học AI; bỏ hai câu app tự điền khi bấm nút | 588 người hoạt động (mỗi giai đoạn: người hoạt động trong giai đoạn đó) | Output |
| Canh chừng · video phát khi tab ẩn | **21,9%** · 07/10–16/11 20,3%, 17–30/11 24,5% (thấp là tốt) | Lần ghi đoạn đã phát có `ly_do_ghi = hidden` hoặc `so_lan_chuyen_tab > 0` | 12.129 lần ghi đoạn đã phát | Output (guardrail) |

Ghi chú:
- Bảng metric thêm điều kiện “không tua bỏ câu hỏi” cho North Star. Điều kiện này chỉ loại 3 trong 2.095 cặp xem xong, các tuần chính không đổi (chỉ tuần 19–25/10 giảm từ 2 xuống 1 người), nên thẻ giữ đúng N3.
- Thẻ Activation và Xem video so theo lớp, không so tháng 10 với tháng 11. Lý do: tháng 10 gần như chỉ có lớp 3A, 3B, còn tháng 11 gần như chỉ có Level 3-4 (insight 2), nên so theo tháng thực chất là so hai lớp khác nhau.
- Độ trễ AI (bảng metric, dòng 8) chưa lên thẻ vì đã đủ 6 thẻ. Số đã có ở bảng metric: trung vị khoảng 2,4 giây, P90 khoảng 4,75 giây.
- Thẻ Trợ giảng AI không tính hai câu app tự điền khi bấm nút, nhưng vẫn tính tin cộc lốc và ngoài bài, vì nhãn Chặng 3 chỉ có trên mẫu 300 tin. Trong mẫu, 12,7% tin tự gõ là cộc lốc hoặc ngoài bài, nên 29,8% là mức trần ([`3-labeling/agreement.md`](3-labeling/agreement.md), mục Đọc kết quả).

### B. Theo tính năng
*(Biểu đồ tổng hợp 3 tính năng: [`dashboard/phan_b_tong_hop.png`](dashboard/phan_b_tong_hop.png); dữ liệu tổng hợp không chứa chữ người học lưu tại [`dashboard/data_phan_b/`](dashboard/data_phan_b/).)*

- **Video ([`phan_b_1_video_dropoff.png`](dashboard/phan_b_1_video_dropoff.png)):** Đường tỷ lệ đạt mốc % độ dài trên 4.930 cặp `người × video` tụt mạnh **46,8 điểm % ngay trong 10% đầu** (từ 100% xuống **53,2%** ở mốc 10%), sau đó phẳng dần (**50,4%** ở mốc 20%, **45,8%** ở mốc 50%, **42,5%** ở mốc 80% và **37,5%** ở mốc 100%). Nghĩa là gần một nửa số lượt mở video bị bỏ dở rất sớm, còn ai đã qua 10% đầu thì đa số xem tới hết.
- **Trợ giảng AI ([`phan_b_2_ai_positions.png`](dashboard/phan_b_2_ai_positions.png)):** Trong 1.636 tin chat sạch (`07/10–30/11`), có **1.321 tin** ghi nhận vị trí trong video (`846` tin tự viết và `475` tin bấm nút — phần lớn tin bấm nút chiếm tỷ trọng cao ở `140–220s` quanh các slide/câu hỏi giữa bài). Các ngày học dồn nhiều câu hỏi nhất là **Ngày 1** (`496` tin, `333` tự viết, trung vị vị trí `185,5s`), **Ngày 4** (`208` tin, `153` tự viết, trung vị `156,7s`) và **Ngày 3** (`176` tin, `110` tự viết, trung vị `151,7s`).
- **Trợ giảng AI · mức chủ động, Chặng 3 ([`phan_b_4_ai_muc_chu_dong.png`](dashboard/phan_b_4_ai_muc_chu_dong.png)):** Trên mẫu 300 tin do model gắn nhãn, 36,3% tin là bị động (một phần ba số tin là câu app tự điền khi bấm nút), 31,7% là tự hỏi, chỉ 23,3% là đào sâu hoặc kiến tạo. Người nhắn hơn 10 tin có nhiều tin bị động hơn (41,2% so với 28,3%), còn tỷ lệ đào sâu như nhau (16,6% so với 16,8%). Nhãn model chỉ khớp nhãn tay 3/30 nên đây là ước lượng thô. Chi tiết ở [`3-labeling/agreement.md`](3-labeling/agreement.md).
- **Sổ hiểu bài ([`phan_b_3_so_hieu_bai.png`](dashboard/phan_b_3_so_hieu_bai.png)):** Từ ngày ra mắt `17/11–30/11` (314 người hoạt động), có **113 người (36,0%)** mở tab sổ nhưng chỉ **25 người (8,0%)** viết ít nhất 1 ý chính, và **16 / 25 người (64,0%)** nhờ Snoop nhận xét lại từ 2 lần trở lên. Hoạt động gần như đi ngang ở mức thấp (4–11 người mở/ngày, 0–4 người viết/ngày) và chỉ tăng vọt duy nhất vào **27/11** (**45** người mở · **9** người viết · **7** người sửa lại).

### C. Phân nhóm người dùng (điền ở Chặng 4)

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **46,8% lượt mở video rơi rụng ngay trong 10% đầu tiên** (`2.622 / 4.930` cặp đạt mốc ≥10%), nhưng trong nhóm vượt qua được 10% đầu, có tới **79,9%** (`2.095 / 2.622`) đi tới ngưỡng xem hết ≥80%. | Người học hay bấm mở nhầm video, xem lướt mục lục/đầu bài rồi thoát, hoặc nản ngay đoạn mở đầu khi thấy video không đúng phần mình cần; đồng thời `mo_tu_giay = 0` trong Chặng 1 làm người quay lại phải mở lại từ đầu. | Gắn nhãn lý do rời ở 10% đầu (lỗi lưu vị trí xem dở hay nội dung mở đầu dài dòng); tối ưu lại 30 giây đầu và khôi phục đúng mốc `mo_tu_giay` khi người học quay lại. |
| 2 | **Dashboard tổng thực chất là dashboard của một lớp.** Lớp AI20K Level 3-4 chiếm 487/588 người hoạt động (82,8%), và từ tuần 09/11 trở đi, 100% người đạt North Star thuộc lớp này. Các lớp khác gần như không dùng: Level 2 có 17/362 tài khoản hoạt động (4,7%), 3A 44/329 (13,4%), 3B 40/328 (12,2%), 2A và 2B 0/148. Lớp 3A và 3B chỉ học trong tháng 10 (10 người đạt North Star tuần 12–18/10, về 0 sau 01/11). Ngay trong Level 3-4, North Star giảm từ 122 xuống 95 rồi 57 người qua ba tuần liên tiếp. Bảng số: [`dashboard/data_phan_a/theo_lop.csv`](dashboard/data_phan_a/theo_lop.csv). | Giả định, chưa kiểm được trên data: có thể chỉ lớp Level 3-4 được giao học trước trên Preclass gắn với buổi lớp, còn các lớp khác chỉ được tạo tài khoản hàng loạt (10/09, 05/11). 3A, 3B có thể đã hết khoá hoặc chỉ dùng thử. Việc giảm trong Level 3-4 có thể do lịch học thưa dần hoặc hết háo hức ban đầu. Data không có lịch buổi lớp nên không tách được hai khả năng này. | (1) Hỏi đội vận hành lớp nào được giao dùng Preclass và lịch buổi lớp từng lớp, rồi tính lại các thẻ chỉ trên lớp được giao. (2) Thêm bộ lọc theo lớp cho dashboard và không so tháng 10 với tháng 11 như thể sản phẩm tốt lên, vì đó là hai lớp khác nhau. (3) Theo dõi North Star của Level 3-4 tuần 30/11–06/12: nếu còn giảm, xem tuần đó có buổi lớp không trước khi kết luận người học bỏ app. |
| 3 | **Kiểm Giả thuyết 1 (viết chung):** Trong 583 người mở video (`07/10–30/11`), nhóm **có tự viết chat AI** (`174` người) có **64,9%** hoàn thành ≥ 1 video (trung bình **7,86** video/người) và **82,2%** quay lại ≥ 2 ngày (trung vị 4 ngày), cao hơn hẳn nhóm **không tự viết chat AI** (`409` người: **23,2%** hoàn thành ≥ 1 video, trung bình **1,78** video, **62,3%** quay lại ≥ 2 ngày). | Có thể việc hỏi AI giúp gỡ vướng kịp thời nên học trọn bài hơn, **nhưng cũng có thể do thiên lệch tự chọn (selection bias)**: những người vốn chăm học hơn thì vừa xem nhiều video vừa hay hỏi AI hơn. | **Chưa đủ cơ sở kết luận nhân quả** dù số ủng hộ mạnh tương quan thuận ở Giả thuyết 1. Cần phân tầng theo mức chủ động & đọc kỹ log chat ở **Chặng 3–4** để xem câu hỏi của họ có thật sự giúp hiểu bài hay chỉ là người chăm học hỏi nhiều. |

Giả thuyết ở Bước 1 được kiểm: **Giả thuyết 1 được ủng hộ về mặt tương quan** (nhóm tự viết chat AI hoàn thành video cao gấp 2,8 lần — 64,9% so với 23,2%), nhưng chưa chứng minh được nhân quả; **Giả thuyết 2** quan sát được tin chat dồn nhiều ở `150–190s` của các ngày đầu (Ngày 1–5) trong khi rơi rụng video tập trung ở `0–10%` đầu bài nên chưa khớp hoàn toàn ở đầu video; **Giả thuyết 3** sẽ kiểm trực tiếp bằng gắn nhãn 300 tin ở Chặng 3.
