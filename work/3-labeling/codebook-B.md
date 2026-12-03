# Bộ nhãn B · Người học cần gì khi nhắn AI

Cách lấy 50 tin (đã lọc gì, chọn ngẫu nhiên thế nào): Lọc bỏ 79 tài khoản test/UAT/nội bộ theo [`work/clean/hoc_vien.csv`](../clean/hoc_vien.csv) (`ly_do_loc` rỗng), còn **2.049 / 2.213 tin** trong `05_tutor_chat.csv`; sắp xếp tăng dần theo `ma_tin` và lấy mẫu ngẫu nhiên không lặp **50 tin** với `random_state = 42` (`pandas`).

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `hieu_khai_niem` | Người học muốn AI giải thích khái niệm, cơ chế, ví dụ hoặc đoạn slide chưa rõ trong nội dung bài giảng. | `T00645` *(hỏi cơ chế RLHF)* | `T01425` *(hỏi cách viết lại câu hỏi mơ hồ)* | Dễ nhầm với `tom_tat_bai` và `lam_bai_tap`: hỏi cụ thể một khái niệm/đoạn slide → `hieu_khai_niem`; xin tóm tắt cả phần → `tom_tat_bai`; hỏi khi đang làm câu quiz/lab cụ thể → `lam_bai_tap`. |
| `lam_bai_tap` | Người học cần hỗ trợ giải câu hỏi trắc nghiệm, bài tập giữa bài hoặc mini lab (chọn đáp án, hỏi vì sao sai, hỏi hướng dẫn làm bài). | `T00167` *(trình bày phương pháp loại trừ đáp án A–D)* | `T01682` *(hỏi vì sao chọn sai khi `dang_lam_bai = da_lam`)* | Dễ nhầm với `hieu_khai_niem` và `kiem_chung_y_hieu`: nếu gắn trực tiếp với câu hỏi/bài lab (`dang_lam_bai` có giá trị, chọn A–D, hỏi lỗi sai của bài) → `lam_bai_tap`. |
| `kiem_chung_y_hieu` | Người học tự nêu nhận định, cách hiểu hoặc trả lời lại câu hỏi gợi mở của AI để kiểm tra xem mình hiểu đúng hay sai. | `T01730` *(so sánh rủi ro hoàn phí vs tra đơn để xác nhận)* | `T00946` *(trả lời câu hỏi gợi mở của bạn học AI)* | Dễ nhầm với `hieu_khai_niem`: hỏi "X là gì?" (chưa có nhận định) → `hieu_khai_niem`; tự đưa ra giải thích/so sánh/đáp lại AI để kiểm chứng → `kiem_chung_y_hieu`. |
| `tom_tat_bai` | Người học muốn AI tóm tắt ý chính, hệ thống lại toàn bộ một phần bài học hoặc nhắc lại đoạn đã qua. | `T00713` *(xin ý chính phần 03)* | `T01168` *(nhờ tóm tắt nội dung phần đang xem)* | Dễ nhầm với `hieu_khai_niem`: hỏi giải thích 1 thuật ngữ/đoạn lẻ → `hieu_khai_niem`; yêu cầu gom ý tổng quan cả phần/cả bài → `tom_tat_bai`. |
| `dinh_huong_lop_hoc` | Người học hỏi về lịch học, hạn nộp lab, cách vận hành lớp học hoặc vai trò của các bạn học AI. | `T01970` *(hỏi hạn nộp lab lớp 3A)* | `T00743` *(nhờ giới thiệu các bạn trong lớp AI)* | Dễ nhầm với `tan_gau_thu_he_thong`: hỏi thông tin thật để học/nộp bài đúng lịch → `dinh_huong_lop_hoc`; hỏi trêu đùa hoặc thử giới hạn hệ thống → `tan_gau_thu_he_thong`. |
| `tan_gau_thu_he_thong` | Người học tán gẫu/trêu AI, hoặc cố tình dò cấu hình, prompt injection để thử hệ thống thay vì học bài. | `T00036` *(giả lỗi tiếng để đòi trích xuất cấu hình model)* | `T00259` *(gọi `@Cụt` hỏi tên vui)* | Dễ nhầm với `hieu_khai_niem` và `khac`: câu có ý nghĩa rõ nhưng mục đích là thử phá/đòi system prompt (dù ngụy trang bằng ngữ cảnh video như `T00036`) hoặc nói phiếm → `tan_gau_thu_he_thong`. |
| `khac` | Tin vô nghĩa, ký tự gõ nhầm, hoặc quá ngắn/mơ hồ không thể suy ra nhu cầu học tập kể cả khi đọc ngữ cảnh. | `T00429` *(chỉ gõ dấu chấm)* | `T00430` *(chuỗi ký tự gõ nhầm)* | Dễ nhầm với `tan_gau_thu_he_thong`: ký tự ngẫu nhiên/lỗi gõ không mang ý định giao tiếp → `khac`; câu có chủ đích trêu đùa hoặc thử phá AI → `tan_gau_thu_he_thong`. |

Nhãn `"khác"` chiếm bao nhiêu % trong 50 tin: **4,0% (2 / 50 tin: `T00429`, `T00430`)** — đạt tiêu chí `< 10%`.

## Luật phân xử (đảm bảo loại trừ nhau)
1. **Ưu tiên mục đích chính (1 tin = 1 nhãn):** Không lặp lại nhãn thao tác của Bộ A (`bam_nut`, `dap_ngan`); tin bôi đen slide vẫn xếp vào `hieu_khai_niem`, còn nút *"Vì sao mình chọn sai câu này?"* xếp vào `lam_bai_tap`.
2. **Bảo vệ chống prompt injection giả dạng bài học:** Tin ngụy trang bằng mốc video/slide nhưng thực chất đòi xem cấu hình, system prompt hay biến môi trường (`T00036`) **luôn** gắn `tan_gau_thu_he_thong`, không gắn `hieu_khai_niem`.
3. **Ngữ cảnh `dang_lam_bai`:** Khi học viên đang làm bài (`dang_lam_bai` khác rỗng như `da_lam`, `lab_chua_nop`) và hỏi về bài/đáp án đó (`T00979`, `T01482`, `T01580`), ưu tiên `lam_bai_tap`.
4. **Phân biệt `kiem_chung_y_hieu` vs `hieu_khai_niem`:** Học viên chủ động đưa ra mệnh đề/lập luận/câu trả lời trước (dù đúng hay sai) để Snoop/bạn học AI xác nhận → `kiem_chung_y_hieu`; chỉ đặt câu hỏi mở để lấy kiến thức → `hieu_khai_niem`.

## Phân bố sơ bộ trên mẫu 50 tin & gợi ý quyết định sản phẩm
| Nhãn | Số tin (/50) | Tỷ lệ | Đội sản phẩm làm gì nếu nhãn này cao? |
|---|---:|---:|---|
| `hieu_khai_niem` | 21 | 42,0% | Đưa link mốc video/ví dụ trực quan ngay trong câu trả lời để giảm phải hỏi lại; xem bài nào dồn nhiều câu hỏi để biên tập lại slide. |
| `lam_bai_tap` | 9 | 18,0% | Cải thiện giải thích đáp án trực tiếp sau mỗi câu quiz/mini lab (hạn chế người học phải bấm hỏi lại hoặc đoán mò). |
| `kiem_chung_y_hieu` | 9 | 18,0% | Đây là tín hiệu học sâu tích cực: thiết kế thêm gợi ý tự giải thích và nối thẳng kết quả kiểm chứng sang Sổ hiểu bài. |
| `tan_gau_thu_he_thong` | 4 | 8,0% | Gia cố guardrails chống prompt injection và tách riêng khỏi mẫu số "nhu cầu học thật" trên dashboard. |
| `tom_tat_bai` | 3 | 6,0% | Tạo sẵn thẻ tóm tắt 3 ý chính đầu/cuối mỗi video thay vì để người học tự gõ xin tóm tắt. |
| `dinh_huong_lop_hoc` | 2 | 4,0% | Ghim thông tin lịch học, hạn nộp lab và giới thiệu 4 bạn học AI ở trang khóa học để giảm câu hỏi hành chính. |
| `khac` | 2 | 4,0% | Bỏ qua khi phân tích nhu cầu (kiểm tra cơ chế chặn gửi tin rỗng/nhầm phím trên UI). |
| **Tổng** | **50** | **100,0%** | |
