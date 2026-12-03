# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

Huy dùng thử ngày 3/12, sau ngày xuất data (30/11), nên dấu vết của lần thử này không có trong `data/`. Bảng dưới nối từng bước với dòng dữ liệu theo [mô tả data](../docs/data-dictionary.md), và kiểm trên data ở những chỗ có ghi số.

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| Đăng nhập, vào Lớp học AI | `02`: `logged_in`, `session_started`, `view_opened` | `thiet_bi`, `man_hinh` = `classroom` | **Nói được:** vào app lúc nào, bằng thiết bị gì, mở màn nào. **Không nói được:** ở lại bao lâu. Phiên mở rồi để tab cả tuần vẫn chỉ là một `session_started`. `session_started` chỉ có từ 06/10, dù file `02` bắt đầu ghi từ 25/09. |
| Mở một module, xem video ít nhất 3 phút | `04`: `video_opened`, `video_segments_flushed` | `video`, `ngay_hoc`, `mo_tu_giay`, `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_chuyen_tab` | **Nói được:** đoạn nào của video đã phát, dừng hay chuyển tab bao nhiêu lần. **Không nói được:** người học có nhìn màn hình không. Video vẫn chạy khi chuyển sang tab khác, nên “đã phát” chưa phải “đã xem”. Trên app, “video” là từng phần bài giảng slide có thuyết minh: mục lục có 130 phần, đúng bằng 130 dòng của `03`. |
| Video chạy tới cuối | `04`: `video_ended` | (chỉ có tên sự kiện) | **Nói được:** trình phát đã chạy tới giây cuối. **Dấu vết có thể nói sai:** tua thẳng tới cuối (`video_seeked`) cũng sinh ra `video_ended` mà không xem hết. Trên data: 44 trên 2.264 lần `video_ended` có một lần tua tới ≥95% độ dài video, cùng người cùng video, trong 10 phút trước đó. Ngã rẽ N3 ở Chặng 2 đo kỹ hơn. |
| Trả lời câu hỏi bật lên giữa video | Không có file nào ghi kết quả câu hỏi. Chỉ có `04`: `video_seeked` khi tua vượt qua câu hỏi | `tua_qua_cau_hoi` | **Không nói được:** trả lời đúng hay sai. Lúc thử, câu trả lời “C” gõ vào khung trao đổi hiện thành một tin chat, và Snoop hỏi lại lý do thay vì đưa đáp án. Trong `05`, 3 tin chỉ có một chữ cái A–D đều ghi `kieu = question`, `dang_lam_bai` trống, nên **log ghi câu trả lời bài tập thành câu hỏi**. |
| Hỏi trợ giảng Snoop một câu (ảnh dưới) | `05` | `kenh`, `kieu`, `agent_tra_loi`, `vi_tri_trong_video_giay`, `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `do_tre_ms` | **Nói được:** hỏi gì, ở giây nào của bài, AI trả lời gì, mất bao lâu. **Không nói được:** câu trả lời có giúp người học hiểu không. Data không có cột hay sự kiện nào đánh giá câu trả lời; trong ảnh, câu trả lời của Snoop cũng không có nút đánh giá. App có màn Phản hồi chung, nhưng data chỉ ghi lượt mở màn đó (`man_hinh = feedback`), không ghi nội dung. |
| Bạn học AI lên tiếng, trả lời bạn ấy | `06` (lời AI hiện ra), `05` (tin trả lời) | `06`: `agent`, `loi_ai_ma` · `05`: `kenh` = `video_discussion_reply`, `kieu` = `reply`, `dang_tra_loi_loi_ai_ma` | **Nói được:** lời nào hiện ra ở giây nào, người học có trả lời không. **Không nói được:** người học có đọc lời đó không. Lời hiện lại mỗi lần xem lại đoạn đó, nên đếm dòng `06` là đếm lần hiện, không phải số lời khác nhau. Câu của Huy trong ảnh vừa đáp ý Naveen hỏi vừa gọi Snoop, nên khó xếp vào đúng một loại. |
| Bôi đen một câu trên slide để hỏi | `05`, câu do app tự điền “giải thích giúp mình đoạn này trong bài giảng: …” | `cau_hoc_vien_viet` | **Dấu vết nói sai mức chủ động:** câu do app tự điền có cùng `kieu = question` như câu tự gõ. 434 tin bôi đen slide và 105 tin “Vì sao mình chọn sai câu này?”, tổng 539 trên 2.213 tin (24%). Phải tách ra trước khi đếm “người học hỏi AI” (Chặng 3, nhãn `bam_nut`). |
| Mở Sổ hiểu bài, viết một ý, nhờ Snoop nhận xét | `08`: `so_hieu_bai_opened`, `so_hieu_bai_reviewed` · `07`: một dòng mỗi ý | `08`: `so_y_da_viet`, `lan_nho_nhan_xet` · `07`: `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet` | **Nói được:** mở sổ, viết bao nhiêu ý, nhờ nhận xét mấy lần. **Không nói được:** các bản nháp trước. `07` chỉ giữ bản cuối, nên không biết người học có sửa theo nhận xét không. Chỉ có từ 17/11, ngày sổ ra mắt. Trên app, mỗi phần có 3 ý chính soạn sẵn kèm mốc giảng (Ngày 5, phần 1: 02:10, 02:44, 03:24), khớp `so_y_cua_phan`. |

**Đối chiếu trên app** (Huy mở lại app ngày 3/12, chỉ xem, không gửi tin):

* **Data nói thiếu tiến độ học:** phần bài Huy dừng ở 4:37/4:49 vẫn hiện “Chưa hoàn thành”, tiến độ tổng 0/130. Mở lại bài thì phát từ 0:03, không tiếp tục từ chỗ đã dừng. Vậy `mo_tu_giay > 0` không phải lúc nào cũng có, kể cả khi người học quay lại đúng phần đã xem dở.
* **Người học không xem lại được câu đã hỏi:** mở lại bài Ngày 5 thì khung trao đổi trống, hai lượt hỏi Snoop lúc 15:29 và 15:37 không hiện lại.
* **App có, data không có:** chuỗi ngày học, nhập câu hỏi bằng giọng nói, ghi chú tự do trong Sổ hiểu bài (Snoop không nhận xét phần này), nút “Ghi chú của Dino”. Data cũng không phân biệt được câu hỏi gõ tay với câu hỏi nói bằng giọng.
* **Data có, menu không còn:** `man_hinh` có `sandbox`, `assessment`, `progress`, nhưng menu hiện chỉ còn Trang chủ, Khóa học của tôi, Lớp học AI, Review track, Phản hồi.

**Câu hỏi Snoop và câu trả lời** (ảnh chụp, 3/12, bài Ngày 5 · Demo chạy được, sản phẩm vẫn gãy): ![](./img/snoop-1.png)

* **Hỏi (15:37):** “chẳng phải model càng tốt thì hệ thống cho đầu ra càng tốt hay sao trợ giảng snoop?”
* **Snoop trả lời:** “không hẳn”, kèm ba ý: model tốt chỉ kéo tỉ lệ sai xuống chứ không xoá hẳn; cùng câu hỏi, cùng model vẫn có thể ra hai đáp án; ví dụ LogiX. Kết lại bằng “phải thiết kế cho lúc sai”, và dẫn 3 mốc trong bài giảng (Phần 1 · 02:10, 02:22, 02:28).
* **Trước đó (15:29):** Huy trả lời “C” cho một câu hỏi, Snoop không đưa đáp án mà hỏi lại vì sao chọn C.

Câu trả lời đó có giúp bạn hiểu không, vì sao: …

## Core Action Card (Bước 2)

**Core job của người học:**

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | | | |
| Xem video | | | |
| Trợ giảng AI | | | |
| Sổ hiểu bài | | | |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action … thường xảy ra …, vì …. Vì vậy nhịp đo hợp là …, không phải ….

**Quan sát từ `02_app_sessions.csv` và `04_video_events.csv`** (script [`scripts/c1_nhip.py`](scripts/c1_nhip.py); **chưa lọc tài khoản test, UAT**, việc lọc làm ở Chặng 2):

* **Vào app ngày thường, buổi sáng.** 1.939 lần `session_started` của 583 người (06/10–30/11): 87% vào thứ 2 đến thứ 6, chỉ 14% vào thứ 7 và chủ nhật. Giờ đông nhất là 9h (20% số phiên). Theo buổi: sáng 6–12h 39%, chiều 30%, tối 25%.
* **Nội dung mỗi ngày học được xem dồn quanh một ngày.** Đếm `video_opened` theo `ngay_hoc`: trung vị 59% lượt mở nằm trong ±1 ngày quanh ngày có nhiều lượt mở nhất. Từ ngày học 3 đến 11, mỗi ngày học có đỉnh ở một ngày làm việc liên tiếp, từ 10/11 đến 19/11 (ngày học 8 có 79% lượt mở trong ±1 ngày quanh đỉnh 16/11). Ngày học 26–27 có đỉnh 14–15/10, nên có ít nhất hai khoá học lệch lịch trong cùng data.
* **Phần lớn chỉ vào một ngày.** Tính theo ngày có `session_started`: 51% người chỉ có 1 ngày, 10% có từ 5 ngày trở lên. Người có từ 2 ngày thì khoảng cách trung vị giữa hai ngày vào app là 3 ngày, không phải mỗi ngày.

Đọc cùng nhau: người học không vào đều mỗi ngày mà vào theo từng buổi học, xem nội dung của buổi đó quanh đúng ngày học. Data không có lịch lớp, nên đây là suy từ hành vi.
