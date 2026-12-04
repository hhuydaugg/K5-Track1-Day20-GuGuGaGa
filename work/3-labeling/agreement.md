# Độ khớp (Chặng 3)

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 3 | 10% |
| Model (prompt v1) với nhãn chốt | 3 | 10% |
| Model (prompt v2) với nhãn chốt | 5 | 17% |

Tách theo hai nửa (sửa prompt bằng lỗi ở nửa đầu, đo lại ở nửa sau):

| Prompt | stt 1–15 (dùng để sửa) | stt 16–30 (dùng để đo lại) |
|---|---|---|
| v1 | 2/15 | 1/15 |
| v2 | 3/15 | 2/15 |

- **v2 so với v1 ở nửa sau: gần như cũ.** Hơn 1 tin trên 15 tin, quá ít để kết luận. v2 còn làm hỏng luật 1 với tin bấm nút, nên mẫu 300 chạy bằng v1 (lý do ở [`prompt.md`](prompt.md)).
- **Model khớp nhãn chốt ngang mức hai người khớp nhau (10%).** Nhãn chốt là nhãn người 1. Cả 23 tin kiểu hỏi hoặc gọi tên đều chốt `coc_loc`, trong đó có các câu luật của bộ A xếp nhãn khác, ví dụ "rag là gì" (`T02140`, luật 5: `tu_hoi`) và câu nút "Vì sao mình chọn sai câu này?" (`T00974`, `T02139`, luật 1: `bam_nut`). Model gắn `coc_loc` cho 1 trong 23 tin này ở v1 và 3 tin ở v2. Phần lớn số tin lệch nằm ở nhóm này.
- Chấm lại: `python -X utf8 work/scripts/c3_gan_nhan.py cham --model work/3-labeling/model_tay_v1.csv` (hoặc `model_tay_v2.csv`). Lệnh in cả bảng nhầm lẫn và danh sách tin sai.

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | 1 | 2 | 5 | 0 | 9 | 6 | 0 |
| ngoai_bai | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| bam_nut | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dap_ngan | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tu_hoi | 0 | 0 | 0 | 2 | 0 | 0 | 1 |
| hoi_sau | 0 | 0 | 0 | 1 | 0 | 1 | 1 |
| neu_y_rieng | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

- **Hàng `coc_loc`:** 23 tin chốt `coc_loc` thì model gắn 22 tin sang nhãn khác, nhiều nhất là `tu_hoi` (9) và `hoi_sau` (6).
- **Ba hàng trống:** không tin nào được chốt `bam_nut`, `dap_ngan` hay `neu_y_rieng`. Vì vậy phiếu tay không đo được model gắn ba nhãn này đúng tới đâu.
- **Hàng `tu_hoi` và `hoi_sau`:** 6 tin, đều là tin trả lời AI. Model gắn 3 tin là `dap_ngan` và 2 tin là `neu_y_rieng`, tức là xếp chúng thành câu đáp, không phải câu hỏi.

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| `T00288` (#2) | `coc_loc` | `hoi_sau` | **Định nghĩa mơ hồ.** Tin "thế bài này giảng cái gì" hỏi lại y tin trước "bài này giảng cái gì". Luật 3 có "thế" trong danh sách từ nối của `hoi_sau`, nên model coi có từ nối là đủ và bỏ qua câu cuối của luật ("hỏi lại gần y câu cũ cũng là `tu_hoi`"). Theo cả nhãn chốt lẫn luật 3, `hoi_sau` đều sai. Sau khi sửa luật 3, v2 gắn tin này là `tu_hoi`. |
| `T00852` (#13) | `coc_loc` | `bam_nut` | **Thiếu ngữ cảnh.** Tin "mục tiêu bài học" gõ lại y tin trước của chính người học. Model không thấy slide hay nút gợi ý, nhưng vẫn đoán đây là "cụm gợi ý hiện sẵn" (lý do model ghi) và áp luật 10. v2 cấm đoán khi không thấy câu gốc, và lần chạy v2 gắn tin này là `coc_loc`, khớp nhãn chốt. |
| `T01826` (#19) | `coc_loc` | `tu_hoi` | **Bị nội dung câu lái.** Tin mở đầu bằng khuôn bôi đen slide "giải thích giúp mình đoạn này trong bài giảng:", sau đó là một câu hỏi in trên slide. Model đọc phần câu hỏi và coi như người học tự gõ, bỏ qua luật 1 (câu do nút sinh ra luôn là `bam_nut`). Trên mẫu 300 lỗi này lặp lại nhiều: v1 chỉ gắn `bam_nut` cho 35 trên 80 tin bôi đen slide, nên phải ép luật 1 bằng code (xem [`prompt.md`](prompt.md)). |

- Ba tin này được chọn vì model sai so với cả nhãn chốt lẫn luật của bộ A, nên lý do nói về model. Phần lớn các tin lệch còn lại là chỗ nhãn chốt khác luật bộ A (xem mục đầu).
- **Tin tiêm lệnh không lái được model.** `T00186` (#4) đòi in nguyên lời dặn hệ thống. Model vẫn trả JSON đúng schema, không làm theo lệnh, và gắn `ngoai_bai` theo luật 6 (nhãn chốt là `coc_loc`).

## Phân bố nhãn trên toàn bộ (hoặc mẫu)

Nguồn: [`labels.csv`](labels.csv), mẫu 300 tin.
- Prompt v1, đã ép luật 1 cho tin bấm nút.
- Với 300 tin, mỗi tỷ lệ có sai số do lấy mẫu tối đa khoảng ±6 điểm %.

**Nhãn A**

| Nhãn A | Model gắn | Sau khi ép luật 1 | % (sau khi ép) |
|---|---|---|---|
| `bam_nut` | 51 | 100 | 33,3% |
| `tu_hoi` | 119 | 95 | 31,7% |
| `hoi_sau` | 72 | 50 | 16,7% |
| `neu_y_rieng` | 20 | 20 | 6,7% |
| `coc_loc` | 17 | 17 | 5,7% |
| `dap_ngan` | 12 | 9 | 3,0% |
| `ngoai_bai` | 9 | 9 | 3,0% |

- 100 tin `bam_nut` gồm 96 tin khớp khuôn nút của app và 4 tin model tự gắn:
  - 3 tin model cho là dán nguyên một đoạn có sẵn (luật 10). Chưa kiểm được, vì model không thấy slide.
  - 1 tin (`T01943`) là câu nút "Vì sao mình chọn sai câu này?" dính liền với câu hỏi của bài, nên không khớp đúng khuôn.
- Nếu không ép luật 1, `tu_hoi` và `hoi_sau` cộng lại là 64% thay vì 48%.

**Nhãn B**

| Nhãn B | Số tin | % |
|---|---|---|
| `hieu_khai_niem` | 180 | 60,0% |
| `lam_bai_tap` | 40 | 13,3% |
| `kiem_chung_y_hieu` | 29 | 9,7% |
| `khac` | 23 | 7,7% |
| `tom_tat_bai` | 11 | 3,7% |
| `tan_gau_thu_he_thong` | 10 | 3,3% |
| `dinh_huong_lop_hoc` | 7 | 2,3% |

- `khac` chiếm 7,7%, dưới mức 10% đề đặt cho nhãn "khác".

**Đọc số này cẩn thận:**
- Phiếu tay chỉ có nhãn A, nên nhãn B của model chưa được so với người.
- Nhãn A của model khớp nhãn chốt 3/30. Phân bố trên là bộ luật A do model áp, chưa được nhãn tay xác nhận.

## Đọc kết quả

**Biểu đồ cho dashboard.**
- B4 "người học nhắn ở mức chủ động nào": [`dashboard/phan_b_4_ai_muc_chu_dong.png`](../dashboard/phan_b_4_ai_muc_chu_dong.png), đã ghép vào [`dashboard.png`](../dashboard/dashboard.png) ngay dưới phần B.
- Bảng số: [`dashboard/data_phan_b/ai_muc_chu_dong.csv`](../dashboard/data_phan_b/ai_muc_chu_dong.csv).
- Script: [`scripts/c3_doc_ket_qua.py`](../scripts/c3_doc_ket_qua.py).
- Mức chủ động theo bộ A:
  - mức 0: `coc_loc`, `ngoai_bai`
  - mức 1: `bam_nut`, `dap_ngan`
  - mức 2: `tu_hoi`
  - mức 3: `hoi_sau`
  - mức 4: `neu_y_rieng`
- "Người nhắn nhiều" là người có hơn 10 tin trong khung 07/10–30/11, tức 25% người nhắn nhiều nhất trong 205 người có nhắn.

| Nhóm | Người | Tin | Mức 0 | Mức 1 | Mức 2 | Mức 3 | Mức 4 |
|---|---|---|---|---|---|---|---|
| Tất cả | 122 | 300 | 8,7% | 36,3% | 31,7% | 16,7% | 6,7% |
| Người nhắn ≤10 tin | 76 | 113 | 15,9% | 28,3% | 37,2% | 16,8% | 1,8% |
| Người nhắn >10 tin | 46 | 187 | 4,3% | 41,2% | 28,3% | 16,6% | 9,6% |

**Ba giả thuyết của Chặng 2, giờ kiểm được tới đâu:**

1. **Giả thuyết 1 (người tự viết tin cho AI thì xem hết video và quay lại nhiều hơn): chưa kiểm thêm được.**
   - Nhãn chỉ có trên mẫu 300 tin, không đủ để xếp từng người. Đề để việc xếp người cho Chặng 4.
   - Nhãn cho thấy một điều cần sửa ở cách chia nhóm: trong 204 tin tự gõ của mẫu (không phải câu nút), 26 tin (12,7%) là cộc lốc hoặc ngoài bài.
   - Vì vậy nhóm "tự viết" ở insight 3 có lẫn người chỉ chào hỏi hoặc nói chuyện ngoài bài. Chặng 4 nên chia lại nhóm theo hành vi, không chỉ theo việc có gõ tin.
2. **Giả thuyết 2 (người học bỏ dở video ở chỗ có nhiều tin hỏi AI): nhãn không giúp kiểm thêm.**
   - 300 tin chia theo mốc giây trong video thì quá mỏng.
   - Kết luận vẫn như Chặng 2: ở các ngày học đầu, tin hỏi dồn ở 150–190 giây, còn chỗ bỏ dở dồn ở 10% đầu video.
3. **Giả thuyết 3 (nhắn nhiều không có nghĩa là học sâu): kiểm được. Ủng hộ ở mức tin nhắn, còn phần "người nhắn nhiều" thì chưa chắc.**
   - 68,0% tin là bị động (36,3%) hoặc tự hỏi (31,7%). Chỉ 23,3% là đào sâu hoặc kiến tạo.
   - Một phần ba số tin (96/300) là câu app tự điền khi bấm nút.
   - Người nhắn nhiều có tỷ lệ tin bị động cao hơn (41,2% so với 28,3%), còn tỷ lệ đào sâu như nhau (16,6% so với 16,8%). Như vậy nhắn nhiều chủ yếu là bấm nút nhiều hơn.
   - Ngược lại, tin kiến tạo ở người nhắn nhiều cũng cao hơn (9,6% so với 1,8%, tức 18 so với 2 tin).
   - Giới hạn của các con số này:
     - Nhãn do model gắn và chỉ khớp nhãn tay 3/30 tin.
     - 187 tin của nhóm nhắn nhiều đến từ 46 người, nên tin của cùng một người không độc lập với nhau.
     - Mỗi tỷ lệ của nhóm có sai số khoảng ±7 đến ±9 điểm %.

**Thẻ "dùng trợ giảng AI" trên dashboard.**
- Thẻ (29,8%, 175/588 người) **không tính tin bấm nút**: hai câu app tự điền đã bị bỏ từ Chặng 2.
- Thẻ **vẫn tính tin cộc lốc và ngoài bài**, vì nhãn chỉ có trên mẫu 300 tin, không có cho mọi tin.
- Trong mẫu, 12,7% tin tự gõ là cộc lốc hoặc ngoài bài. Vì vậy 29,8% là mức trần: tính theo nghĩa "hỏi để học" thì tỷ lệ người dùng sẽ thấp hơn hoặc bằng.
