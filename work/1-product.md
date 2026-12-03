# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

*(Phần bảng dấu vết do Huy phụ trách chính; Quỳnh Anh sẽ soát chéo sau khi Huy điền.)*

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| | | | |

**Câu hỏi Snoop và câu trả lời (Quỳnh Anh):** ![Câu hỏi Snoop của Quỳnh Anh](./img/snoop-quynhanh.jpg)

<!-- Huy dán thêm ảnh chụp câu hỏi Snoop của mình vào đây: ![Câu hỏi Snoop của Huy](./img/snoop-huy.png) -->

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

**Quan sát từ `02_app_sessions.csv` (và đối chiếu sơ bộ `04_video_events.csv` trên data gốc trước khi lọc N1 — Huy sẽ kiểm chứng & bổ sung chi tiết sau bước N1):**
- **Theo thứ trong tuần (`02_app_sessions.csv`):** Hoạt động tập trung vào các ngày trong tuần, cao nhất là **Thứ Hai** (313 tài khoản / 1.175 sự kiện), **Thứ Ba** (273 / 933) và **Thứ Sáu** (241 / 988); sang cuối tuần giảm mạnh chỉ còn khoảng một nửa (**Thứ Bảy**: 150 / 427; **Chủ Nhật**: 147 / 619). Hành vi trên `04_video_events.csv` cũng có đúng nhịp tương tự (Thứ Hai: 311 người, Thứ Bảy–Chủ Nhật: 154 và 134 người).
- **Theo số ngày hoạt động mỗi tuần (`02_app_sessions.csv`):** Trong các cặp `người học × tuần` có phát sinh hoạt động, phần lớn chỉ vào app **1 ngày/tuần** (684 lượt) hoặc **2 ngày/tuần** (257 lượt) — chiếm khoảng **81,9%** tổng số tuần hoạt động (941 / 1.149); rất ít người vào 6–7 ngày/tuần (23 lượt, ~2,0%). Nếu dùng DAU để đánh giá, đa số người học nghiêm túc theo lịch buổi học sẽ bị hiểu nhầm là "rời bỏ".
- **Theo khung giờ & đợt `ngay_hoc`:** Phiên truy cập dồn vào giờ học/ôn bài trong ngày (cao nhất lúc **9h**: 956 sự kiện, **14h**: 533, **16–17h**: 349–346, và **22h**: 346). Ở `04_video_events.csv`, từng `ngay_hoc` lên đỉnh theo từng đợt ngày cụ thể nối tiếp nhau (ví dụ Ngày 1–2 dồn vào 09–10/11, Ngày 3–4 vào 10–11/11, Ngày 5 vào 12–13/11, Ngày 10 vào 18–20/11, Ngày 15 vào 26–30/11) — khớp với giả thuyết nhịp chạy theo lịch buổi lớp.
