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

**Câu hỏi Snoop và câu trả lời (Huy)** (ảnh chụp, 3/12, bài Ngày 5 · Demo chạy được, sản phẩm vẫn gãy): ![Câu hỏi Snoop của Huy](./img/snoop-1.png)

* **Hỏi (15:37):** “chẳng phải model càng tốt thì hệ thống cho đầu ra càng tốt hay sao trợ giảng snoop?”
* **Snoop trả lời:** “không hẳn”, kèm ba ý: model tốt chỉ kéo tỉ lệ sai xuống chứ không xoá hẳn; cùng câu hỏi, cùng model vẫn có thể ra hai đáp án; ví dụ LogiX. Kết lại bằng “phải thiết kế cho lúc sai”, và dẫn 3 mốc trong bài giảng (Phần 1 · 02:10, 02:22, 02:28).
* **Trước đó (15:29):** Huy trả lời “C” cho một câu hỏi, Snoop không đưa đáp án mà hỏi lại vì sao chọn C.

Câu trả lời đó có giúp bạn hiểu không, vì sao: …

**Câu hỏi Snoop và câu trả lời (Quỳnh Anh):** ![Câu hỏi Snoop của Quỳnh Anh](./img/snoop-quynhanh.jpg)

Câu trả lời đó có giúp bạn hiểu không, vì sao:
- **Có giúp nắm nhanh khung chính, nhưng chưa đủ sâu để tự áp dụng ngay.** Khi mình hỏi `"cách định danh cho từng tài liệu"` ở bài *Retrieval & Context Engineering (Nhìn lại Ngày 6)*, Snoop trả lời ngắn gọn, bám đúng nội dung bài và dẫn thẳng tới mốc bài giảng (`Phần 2 · 02:21`) giúp tiết kiệm thời gian tìm lại. Tuy nhiên câu trả lời còn hai điểm hụt: (1) nói *"Gồm bốn trường"* nhưng chỉ liệt kê 3 trường (`mã tài liệu`, `phiên bản`, `ngày hiệu lực`), thiếu 1 trường và (2) chưa có ví dụ bản ghi cụ thể, nên người học vẫn phải xem tiếp đoạn video tại mốc `02:21` hoặc hỏi bồi thêm.
- *(Ghi chú phát hiện giao diện mới: trên thanh đầu trang đã có biểu tượng chuỗi ngày học / streak, tính năng này chưa có trong bản xuất data 30/11/2026.)*

## Core Action Card (Bước 2)

**Core job của người học:** Nắm chắc kiến thức cốt lõi của bài học mới và tháo gỡ ngay các chỗ vướng **trước khi vào buổi lớp**, để lên lớp theo kịp nội dung và thực hành hiệu quả (thay vì phải tự đọc tài liệu rời rạc hoặc đợi tới giờ học mới hỏi giảng viên).

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| **Cả Preclass** | **Người học** hoàn thành việc học bài giảng (xem hết phần chính của video), giải quyết được thắc mắc phát sinh với trợ giảng/bạn học AI và tự kiểm/chốt lại ý chính của bài trước giờ lên lớp. **Xong khi:** nắm được nội dung bài và trả lời/diễn đạt lại được ý chính bằng lời mình. | Người học hiểu được bài mới trước buổi lớp: thể hiện qua việc xem thực chất phần lớn nội dung bài (`video_segments_flushed` phủ đủ bài, không tua bỏ câu hỏi), chủ động hỏi/phản hồi để gỡ vướng và tự viết/ôn được ý chính trong Sổ hiểu bài. | "Mở app" (`session_started`) hay "mở màn hình lớp" (`view_opened`) chỉ là thao tác giao diện (output tiếp cận). Mở app rồi thoát ngay hoặc để tab chạy nền không tạo ra giá trị hiểu bài. |
| **Xem video** | **Người học** xem liên tục nội dung video bài giảng (từ đầu đến phần kết, không tua bỏ) và dừng lại suy nghĩ/trả lời câu hỏi kiểm tra bật lên giữa video. **Xong khi:** đã phát thực chất gần như toàn bộ độ dài video (không tính đoạn xem lặp) và hoàn thành câu hỏi giữa bài. | Video được xem thực chất tới phần lớn thời lượng (tổng độ dài các đoạn duy nhất trong `cac_doan_da_xem` / `do_dai_giay` đạt ngưỡng hoàn thành, không `tua_qua_cau_hoi = 1`, không chỉ nhảy thẳng tới cuối để kích hoạt `video_ended`). | "Mở video" (`video_opened`) chỉ là thao tác bấm phát; ngay cả `video_ended` nếu sinh ra do tua thẳng đến giây cuối hoặc bật tab để đó chạy nền (`hidden`) vẫn chưa chứng minh người học đã tiếp thu nội dung bài. |
| **Trợ giảng AI** | **Người học** đặt câu hỏi thực sự phát sinh từ chỗ mình chưa hiểu (hoặc trả lời câu hỏi gợi mở của bạn học AI), đọc câu trả lời và đối chiếu/hỏi tiếp hoặc tự kiểm lại cho tới khi thông suốt. **Xong khi:** người học giải tỏa được đúng chỗ vướng (nêu được ý hiểu mới, hỏi sâu thêm đúng ý, hoặc làm đúng bước tiếp theo). | Một lượt trao đổi thật sự giúp người học hiểu ra: người học tự gõ câu hỏi học tập (`tu_hoi`), hỏi đào sâu (`hoi_sau`), nêu ý kiến có lý do (`neu_y_rieng`) hoặc phản hồi có suy nghĩ với bạn học AI, rồi quay lại hoàn thành bài/sửa sai chứ không bỏ dở. | "Nhắn tin cho AI" hay việc AI đã xuất ra một câu trả lời (`cau_ai_tra_loi`) mới chỉ là **output** của hệ thống. Nếu người học chỉ bấm nút gợi ý sẵn (`bam_nut`), nhắn cộc lốc (`"ok"`, `"hi"`), hoặc hỏi liên tiếp nhiều lần mà vẫn chưa làm được bài thì chưa có giá trị hiểu bài. |
| **Sổ hiểu bài** | **Người học** tự diễn đạt lại ý chính của phần học bằng ngôn từ của chính mình trong Sổ hiểu bài, gửi Snoop nhận xét và chỉnh sửa/nghe lại đoạn giảng hoặc ôn lại ý đó. **Xong khi:** có ít nhất một ý chính tự viết đạt nhận xét đúng/đủ ý và được ôn lại. | Người học tự viết được ý chính bằng lời mình (`so_hieu_bai_reviewed` có nội dung `hoc_vien_viet`), xem phản hồi `snoop_nhan_xet` và chỉnh sửa lại (`so_lan_nho_nhan_xet >= 2` hoặc hoàn thành lượt `che_do = on_tap`). | "Mở tab Sổ hiểu bài" (`so_hieu_bai_opened`) hay mở Bảng thẻ rồi đóng (`so_hieu_bai_closed`) chỉ là thao tác xem giao diện. Giá trị học tập chỉ xảy ra khi người học tự tổng hợp lại kiến thức bằng lời của mình để kiểm tra mức độ hiểu. |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action **hoàn thành bài giảng trước buổi học (xem video, gỡ vướng với AI và chốt ý chính)** thường xảy ra **theo từng đợt gắn với lịch buổi học trên lớp (1–2 ngày/tuần, dồn vào các ngày học trong tuần)**, vì **người học chỉ vào app khi cần chuẩn bị cho bài mới trước giờ học chứ không phải thói quen tiêu dùng nội dung hằng ngày**. Vì vậy nhịp đo hợp là **theo tuần hoặc theo đợt buổi học (`ngay_hoc`)**, không phải **theo ngày (DAU)**.

**Quan sát từ `02_app_sessions.csv` và `04_video_events.csv`.** Cả hai phần dưới đều tính trên data gốc, **chưa lọc tài khoản test, UAT**; chạy lại sau khi lọc ở Chặng 2 (N1).

*Huy: đếm `session_started` (script [`scripts/c1_nhip.py`](scripts/c1_nhip.py)):*

* **Vào app ngày thường, buổi sáng.** 1.939 lần `session_started` của 583 người (06/10–30/11): 87% vào thứ 2 đến thứ 6, chỉ 14% vào thứ 7 và chủ nhật. Giờ đông nhất là 9h (20% số phiên). Theo buổi: sáng 6–12h 39%, chiều 30%, tối 25%.
* **Nội dung mỗi ngày học được xem dồn quanh một ngày.** Đếm `video_opened` theo `ngay_hoc`: trung vị 59% lượt mở nằm trong ±1 ngày quanh ngày có nhiều lượt mở nhất. Từ ngày học 3 đến 11, mỗi ngày học có đỉnh ở một ngày làm việc liên tiếp, từ 10/11 đến 19/11 (ngày học 8 có 79% lượt mở trong ±1 ngày quanh đỉnh 16/11). Ngày học 26–27 có đỉnh 14–15/10, nên có ít nhất hai khoá học lệch lịch trong cùng data.
* **Phần lớn chỉ vào một ngày.** Tính theo ngày có `session_started`: 51% người chỉ có 1 ngày, 10% có từ 5 ngày trở lên. Người có từ 2 ngày thì khoảng cách trung vị giữa hai ngày vào app là 3 ngày, không phải mỗi ngày.

*Quỳnh Anh: đếm mọi sự kiện ở `02`, và số ngày vào app mỗi tuần:*
- **Theo thứ trong tuần (`02_app_sessions.csv`):** Hoạt động tập trung vào các ngày trong tuần, cao nhất là **Thứ Hai** (313 tài khoản / 1.175 sự kiện), **Thứ Ba** (273 / 933) và **Thứ Sáu** (241 / 988); sang cuối tuần giảm mạnh chỉ còn khoảng một nửa (**Thứ Bảy**: 150 / 427; **Chủ Nhật**: 147 / 619). Hành vi trên `04_video_events.csv` cũng có đúng nhịp tương tự (Thứ Hai: 311 người, Thứ Bảy–Chủ Nhật: 154 và 134 người).
- **Theo số ngày hoạt động mỗi tuần (`02_app_sessions.csv`):** Trong các cặp `người học × tuần` có phát sinh hoạt động, phần lớn chỉ vào app **1 ngày/tuần** (684 lượt) hoặc **2 ngày/tuần** (257 lượt) — chiếm khoảng **81,9%** tổng số tuần hoạt động (941 / 1.149); rất ít người vào 6–7 ngày/tuần (23 lượt, ~2,0%). Nếu dùng DAU để đánh giá, đa số người học nghiêm túc theo lịch buổi học sẽ bị hiểu nhầm là "rời bỏ".
- **Theo khung giờ & đợt `ngay_hoc`:** Phiên truy cập dồn vào giờ học/ôn bài trong ngày (cao nhất lúc **9h**: 956 sự kiện, **14h**: 533, **16–17h**: 349–346, và **22h**: 346). Ở `04_video_events.csv`, từng `ngay_hoc` lên đỉnh theo từng đợt ngày cụ thể nối tiếp nhau (ví dụ Ngày 1–2 dồn vào 09–10/11, Ngày 3–4 vào 10–11/11, Ngày 5 vào 12–13/11, Ngày 10 vào 18–20/11, Ngày 15 vào 26–30/11) — khớp với giả thuyết nhịp chạy theo lịch buổi lớp.

Đọc cùng nhau: người học không vào đều mỗi ngày mà vào theo từng buổi học, xem nội dung của buổi đó quanh đúng ngày học. Data không có lịch lớp, nên đây là suy từ hành vi.
