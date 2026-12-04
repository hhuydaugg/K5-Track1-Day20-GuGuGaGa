# Chặng 4 · Phân nhóm, pro user, trả lời sếp

Tập người: 588 người hoạt động (đã lọc theo N1, `work/clean/hoc_vien.csv`), khoảng 07/10–30/11. Script: `work/scripts/c4_phan_nhom.py` (chia nhóm, phần C của dashboard, chọn pro user) và `work/scripts/c4_pro_user.py` (số liệu chân dung). Bảng theo nhóm: `work/dashboard/data_phan_c/nhom.csv`.

## Định nghĩa nhóm

"Ngày có hoạt động" là ngày có ít nhất 1 dòng ở 02, 04, 05, 07 hoặc 08 (giống N2). "Tin tự viết" là tin ở 05, trừ hai câu app tự điền khi bấm nút. "Trả lời bạn học AI" là tin `kieu = reply` ở 05; 5/167 tin như vậy trả lời lời Snoop tự lên tiếng, vẫn tính chung. Trung vị số ngày có hoạt động là 2, nên "đều" tính từ 3 ngày.

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| Ghé qua | ≤ 2 ngày có hoạt động | 302 | 51,4% |
| Học đều | ≥ 3 ngày, chưa đạt điều kiện chủ động | 212 | 36,1% |
| Học chủ động (pro user) | ≥ 3 ngày **và** (≥ 5 tin tự viết, **hoặc** trả lời bạn học AI ≥ 2 lần, **hoặc** viết ≥ 1 ý trong Sổ hiểu bài) | 74 | 12,6% |

Trong 74 người chủ động: 61 người đạt điều kiện tin tự viết, 20 người đạt điều kiện trả lời bạn học AI, 19 người đạt điều kiện Sổ (một người có thể đạt nhiều điều kiện). 11 người vào nhóm chỉ nhờ Sổ.

**Kiểm nhóm pro user không lẫn tài khoản không phải người học:**
- Cả 74 người lấy từ danh sách đã lọc ở Chặng 2 (đã bỏ tài khoản test, UAT, `dev` và nhóm `(không ghi)`). Theo lớp: 71 AI20K Level 3-4, 2 lớp 3B, 1 lớp 3A. Không ai thuộc nhóm nội bộ.
- Tin bấm nút không tính là tin tự viết, nên không ai vào nhóm chỉ nhờ bấm nút. HVFE6ABE có 28/51 tin là câu nút, nhưng vẫn còn 23 tin tự viết và 19 ý trong Sổ.
- Để video chạy ở tab khác: tỷ lệ đoạn video phát khi ẩn tab gần như bằng nhau giữa ba nhóm (21,5–26,1%). 4/74 người chủ động có hơn nửa số đoạn phát khi ẩn tab. Vẫn giữ họ trong nhóm vì điều kiện chủ động không dựa vào video.
- 4 pro user đều thuộc lớp Level 3-4. HV2F457E có vài tin dò hệ thống (`T01381` xin mã API, `T02133` hỏi đang gọi model gì). Người này vẫn học 15 ngày và hỏi theo đúng ngày học, nên chúng tôi giữ là người học.

## So sánh ba tính năng giữa các nhóm

Ô có dấu * là chỉ số dùng để chia nhóm. Ba nhóm khác nhau ở các ô đó là do định nghĩa, không phải phát hiện.

| Nhóm | Video | Trợ giảng AI | Sổ hiểu bài |
|---|---|---|---|
| Ghé qua (302) | 11,9% có ≥ 1 video xem hết (N3) · TB 0,4 video · 26,1% đoạn phát khi ẩn tab | 17,9%* có tin tự viết · TB 0,7* tin tự viết, 0,0* lần trả lời bạn học AI · 10,9% tin là câu nút | 9,9% mở Sổ · 2,0%* viết ý |
| Học đều (212) | 52,8% · TB 5,8 · 21,7% | 23,6%* · 0,5*, 0,0* · 73,2% tin là câu nút | 23,1% mở Sổ · 0%* |
| Học chủ động (74) | 81,1% · TB 10,2 · 21,5% | 95,9%* · 10,9*, 2,1* · 22,5% tin là câu nút | 45,9% mở Sổ · 25,7%* |

Đọc bảng:
- **Video:** nhóm chủ động xem hết nhiều hơn, nhưng họ cũng vào nhiều ngày hơn (trung vị 6 ngày, so với 4). Khi so cùng số ngày:
  - Người vào 3–6 ngày: 33/43 người chủ động (76,7%) có ≥ 1 video xem hết, so với 66/157 người học đều (42,0%).
  - Người vào từ 7 ngày: 27/31 (87,1%) so với 46/55 (83,6%).
  - Khoảng cách chỉ còn ở người vào vừa phải.
- **Trợ giảng AI:** người học đều dùng AI chủ yếu qua nút. 73,2% tin của họ là câu app tự điền. Nhóm chủ động thấp hơn một phần vì có điều kiện tin tự viết.
- **Sổ hiểu bài:** mở Sổ không nằm trong định nghĩa, nhưng viết ý thì có. Vì vậy chênh lệch 45,9% so với 23,1% chỉ là gợi ý.

## Chân dung 4 pro user (mỗi người đọc 2)

Cách chọn: 3 người tự viết nhiều tin nhất trong nhóm chủ động (HV2F457E, HV2CCF09, HV949369), và người viết nhiều ý nhất trong Sổ (HVFE6ABE).

Nhãn A cho cả 174 tin của 4 người được gắn như mẫu 300 ở Chặng 3: model (prompt v1), rồi ép luật 1 cho câu nút. Nhãn nằm ở `work/4-pro-user/labels.csv`, số đếm ở `nhan_a_theo_nguoi.csv`. Mức chủ động: 0 = `coc_loc`, `ngoai_bai`; 1 = `bam_nut`, `dap_ngan`; 2 = `tu_hoi`; 3 = `hoi_sau`; 4 = `neu_y_rieng`.

Nhãn chưa kiểm tay. Đọc lướt thấy model gắn `hoi_sau` cho ít nhất 3 câu ngắn (`T00678`, `T00696`, `T01426`), nên tỷ lệ mức 3–4 có thể hơi cao. Bỏ 3 câu đó thì thứ tự giữa 4 người không đổi.

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| HV2F457E | 10/11–28/11, 15 ngày, 13 phiên. 53% hoạt động sau 19h. Mở 17 video, xem hết 4. 41% đoạn phát khi ẩn tab | 49 tin, 47 là câu hỏi cho Snoop. 32 tin hỏi khi video đang ở giây 0, tức là hỏi trước khi xem. Hỏi định nghĩa chung (`T01339`), hỏi lại y một câu 3 lần (`T01382`–`T01384`). Nhờ cả việc ngoài bài: gửi tài liệu, gửi slide qua email, gọi điện hỗ trợ (`T01321`, `T01380`, `T01334`) | Mức 0: 11 · mức 1: 2 · mức 2: 33 · mức 3: 2 · mức 4: 1 (6% ở mức 3–4) | **Chỉ nhắn nhiều.** Khi bạn học AI hỏi ngược thì có nêu ý riêng (`T00997`), nhưng chỉ có 2 lần trả lời | Không thấy lấy đáp án. Dùng Snoop như kênh hỏi chung và kênh hỗ trợ | Đúng ý 2/5, một phần 1 (`T02133`), lệch 2 (`T00914`, `T01381`) · Rõ 4/5 · Từ chối nhầm 0/5 | Phân công: Quỳnh Anh. Claude đọc lượt đầu |
| HV2CCF09 | 10/11–17/11, 5 ngày, 3 phiên, hay học buổi sáng (giờ trung vị 11h). Xem hết 21/24 video | 38 tin, trong đó 30 là trả lời bạn học AI, dồn vào ngày học 5 và 8. Giải thích bằng lời mình, có nêu lý do (`T01004`, `T01422`). Có lúc nói thẳng là không biết (`T01420`) | Mức 0: 0 · mức 1: 7 · mức 2: 4 · mức 3: 11 · mức 4: 16 (71%) | **Sâu thật**, nhưng gần hết độ sâu nằm ở câu trả lời bạn học AI: 24/30 câu trả lời ở mức 3–4, câu tự hỏi chỉ 3/8 | Để hiểu: tự lập luận khi bị hỏi ngược | Đúng ý 4/5, lệch 1 (`T00980`) · Rõ 4/5 · Từ chối nhầm 0/5 | Phân công: Huy. Claude đọc lượt đầu |
| HV949369 | 08/11–26/11, 8 ngày, 5 phiên. 47% hoạt động sau 19h. Xem hết 23/25 video. 48% đoạn phát khi ẩn tab | Ngày học 1 (20 tin): hỏi đào sâu về temperature, attention (`T00670`, `T00675`), tự nêu cách hiểu (`T00669`). Từ ngày học 3, 11/16 tin là nhờ tóm tắt, đa số chỉ một câu "tóm tắt phần này" (`T00700`, `T01170`, `T01906`) | Mức 0: 0 · mức 1: 4 · mức 2: 17 · mức 3: 8 · mức 4: 7 (42%) | **Sâu ở ngày đầu**, sau đó chuyển sang nhờ tóm tắt | Để hiểu ở ngày đầu. Về sau để AI tóm tắt hộ | Đúng ý 5/5 · Rõ 5/5 · Từ chối nhầm 0/5 | Phân công: Huy. Claude đọc lượt đầu |
| HVFE6ABE | 09/11–25/11, 15 ngày, 18 phiên. Đều nhất: có hỏi ở 10 ngày học khác nhau (1–11). Giờ trung vị 11h. Xem hết 53/57 video | 28/51 tin là câu nút (17 lần bôi đen slide, 11 lần "Vì sao mình chọn sai câu này?"). Tự hỏi khái niệm ở đúng đoạn đang xem (`T01416`), xin ví dụ áp vào nhóm học của mình (`T00833`). Viết 19 ý trong Sổ, nhờ nhận xét 29 lần | Mức 0: 0 · mức 1: 29 · mức 2: 11 · mức 3: 9 · mức 4: 2 (22%) | **Chăm và đều, nhưng tin chat chủ yếu ở mức 1–2.** Phần tự diễn đạt nằm ở Sổ nhiều hơn ở chat | Để hiểu: hỏi "vì sao sai" sau khi đã làm câu hỏi, không hỏi đáp án trước | Đúng ý 4/5, lệch 1 (`T01877`) · Rõ 5/5 · Từ chối nhầm 0/5 | Phân công: Quỳnh Anh. Claude đọc lượt đầu |

Kết luận về 4 người: 1 người sâu thật (HV2CCF09), 1 người sâu một phần (HV949369), 2 người chủ yếu là nhắn nhiều (HV2F457E, HVFE6ABE). Tính chung, 56/174 tin (32,2%) ở mức 3–4. Mẫu 300 tin của mọi người ở Chặng 3 có 23,3%.

Chấm tay 20 câu trả lời của AI (mỗi người 5 câu, chọn đều theo thời gian trong các câu tự viết hỏi Snoop): đúng ý 15/20, một phần 1/20, lệch 4/20 (`T00914`, `T00980`, `T01381`, `T01877`); rõ 18/20; từ chối nhầm 0/20. Hai câu hỏi lúc đang làm bài (`T00980`, `T01877`) đều bị chấm lệch; cả hai lần Snoop trả lời theo câu trắc nghiệm vừa làm.

## So với số đông

- **Pro user trả lời bạn học AI, số đông thì không.** 64,1% người hoạt động (377/588) đã thấy ít nhất một lời của 4 bạn học AI hiện ra (06, không tính lời Snoop). Chỉ 6,3% (37/588) từng trả lời họ. Không so giữa các nhóm bằng số này, vì trả lời ≥ 2 lần là một điều kiện chia nhóm.
- **Cái sâu đi theo kiểu tin, không chỉ theo người.**
  - Trong mẫu 300 tin rút ngẫu nhiên ở Chặng 3 (không chia nhóm), câu trả lời một lời AI tự lên tiếng ở mức 3–4 là 14/20 (70%). Câu tự hỏi chỉ 56/274 (20,4%).
  - Trong từng pro user, câu trả lời cũng sâu hơn câu tự hỏi (Insight 1).
- **Số đông dùng AI qua nút.** 73,2% tin của nhóm học đều là câu app tự điền. Sau câu trả lời cho câu nút, không có bước nào mời họ nói lại bằng lời mình.
- **Giống nhau giữa các nhóm:**
  - Tỷ lệ đoạn phát khi ẩn tab xấp xỉ nhau (21,5–26,1%).
  - Snoop không đưa đáp án khi người học chưa làm câu hỏi: 0/27 tin hỏi lúc `dang_lam_bai = chua_lam` có câu trả lời nêu đáp án. Đây là đếm bằng khớp chữ "đáp án … là A–D", "chọn … là đúng".
- **Dạy được qua thiết kế không:** có. Hành vi tạo ra độ sâu là trả lời một câu hỏi ngược, và câu hỏi ngược đã có sẵn trong sản phẩm. Phần còn thiếu là cho nó gặp người học đúng lúc họ đang chú ý (xem Đề xuất).

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Độ sâu đến từ lúc người học trả lời bạn học AI hỏi ngược, không từ lúc họ tự hỏi Snoop.**
   - Ở 4 pro user, 32/42 câu trả lời bạn học AI (76,2%) ở mức 3–4, so với 24/132 câu hỏi (18,2%).
   - Người nào cũng vậy:
     - HV2CCF09: 24/30 câu trả lời, so với 3/8 câu hỏi.
     - HV949369: 4/6, so với 11/30.
     - HVFE6ABE: 3/4, so với 8/47.
     - HV2F457E: 1/2, so với 2/47.
   - Ví dụ:
     - `T01004` (HV2CCF09) tự giải thích vì sao hoàn phí cần khắt khe hơn tra đơn: "vừa ảnh hưởng khách hàng, vừa ảnh hưởng đến doanh nghiệp".
     - `T00676` (HV949369) tự giải thích vì sao model không biết thời tiết hôm nay.
     - `T00972` (HVFE6ABE) lấy ví dụ từ việc mình đã nhờ agent làm.
     - `T00997` (HV2F457E), người chỉ có 6% tin ở mức 3–4, cũng nêu ý riêng khi bị hỏi ngược.
   - Giới hạn:
     - Nhãn do model gắn.
     - Theo bộ A, tin giải thích khi trả lời dễ thành `neu_y_rieng`, nên một phần chênh lệch là do cách gắn nhãn.
     - Số câu trả lời ít (42 tin).
     - Câu đáp lại của bạn học AI không phải lúc nào cũng bám ý người học: sau `T00972`, bạn học AI đáp bằng câu chào đầu bài.
2. **Nhắn nhiều chưa phải sâu: khi tự gõ cho Snoop, pro user hay hỏi định nghĩa hoặc nhờ tóm tắt hộ.**
   - Chỉ 24/132 câu hỏi của 4 người ở mức 3–4.
   - Nhờ tóm tắt:
     - HV949369 hỏi "tóm tắt phần này" ở `T00700`, `T01170`, `T01906`. Từ ngày học 3, 11/16 tin của người này là nhờ tóm tắt.
     - HV2F457E hỏi "nội dung chính buổi hôm nay" 3 lần (`T01385`), và nhờ gửi tóm tắt qua email (`T01336`).
   - Trên cả 588 người, 36/1.110 tin tự viết (3,2%) là xin tóm tắt, từ 17 người. Đếm những tin có chữ "tóm tắt", "tóm lại" hoặc "nội dung chính".
     - 29 trong 36 tin thuộc nhóm chủ động.
     - 17 tin đến từ riêng 2 pro user này.
   - Hai trên bốn pro user (HV2F457E, HVFE6ABE) có dưới 25% tin ở mức 3–4.
   - Điều này cho thấy hai việc:
     - Số tin tự viết chỉ đo "làm nhiều". Muốn biết sâu hay không vẫn phải đọc.
     - Snoop đang tóm tắt hộ đúng việc mà Sổ hiểu bài muốn người học tự làm (chế độ `viet`: tự viết lại ý).

**Đề xuất cho sản phẩm:**
- Cho Ducky hoặc Naveen hỏi ngược ngay sau khi Snoop trả lời câu của người học, kể cả câu bấm nút và câu nhờ tóm tắt. Câu hỏi ngược nhắm đúng ý vừa được giải thích. Ví dụ với câu nhờ tóm tắt: "bạn thử nói lại ý chính bằng lời của bạn".
- Lý do: hiện lời bạn học AI tự lên tiếng theo mốc giây của video (06), không gắn với điều người học vừa hỏi. 64,1% người đã thấy lời bạn học AI, nhưng chỉ 6,3% từng trả lời họ.
- Đo bằng hai số, so giữa người có và không có thay đổi:
  - % người có ≥ 1 lần trả lời bạn học AI (nay 37/588).
  - % câu trả lời ở mức 3–4.

**Sự kiện còn thiếu:** Người học có thật sự đọc lời bạn học AI không, và có gõ dở rồi bỏ không.
- 06 chỉ ghi là lời đã hiện ra. Không biết lúc đó tab có đang mở không (21–26% đoạn video phát khi ẩn tab).
- Vì vậy chưa tách được "không thấy" với "thấy mà không trả lời".
- Cần thêm hai sự kiện: lời bạn học AI nằm trên màn hình khi tab đang hiện, và người học bắt đầu gõ trả lời.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ): **Chưa đủ chứng cứ.**
- Log cho thấy người học có xem bài và có dùng AI, nhưng không có số nào đo việc hiểu bài.
- Phần AI duy nhất thấy rõ độ sâu là bạn học AI hỏi ngược, và phần này mới chạm 6,3% người học.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **57 người** đạt North Star tuần 23–29/11, giảm từ đỉnh 122 người (09–15/11) | Số người có ≥ 1 video xem hết theo N3 trong tuần. Chưa tách được là do lớp sắp hết lịch hay do người học bỏ | 588 người hoạt động. Đếm người, không đếm lượt |
| **23,3%** tin hỏi trợ giảng AI ở mức đào sâu hoặc tự nêu ý (70/300) | Nhãn bộ A, mức 3–4 (`hoi_sau`, `neu_y_rieng`). Model gắn, sau đó ép luật 1 cho câu nút | 300 tin rút ngẫu nhiên ở 05 của người hoạt động |
| **6,3%** người từng trả lời bạn học AI (37/588), dù 64,1% đã thấy lời bạn học AI (377/588) | Trả lời: có ≥ 1 tin `kieu = reply` gửi Ducky, Naveen, Cụt hoặc Dino ở 05. Thấy: có ≥ 1 dòng của 4 bạn học AI ở 06. Câu trả lời ở mức 3–4: 14/20, so với câu tự hỏi 56/274 | 588 người hoạt động |

**Một đề xuất cho đội sản phẩm:**
- Đầu tư vào câu hỏi ngược của bạn học AI, gắn với câu người học vừa hỏi.
- Chưa nên mở rộng Snoop để trả lời nhiều hơn.
- Đo bằng % người từng trả lời bạn học AI và % câu trả lời ở mức 3–4.

**Một điều tracking còn thiếu:** Một điểm đo hiểu bài gắn với `ma_hv`.
- Log có ghi `dang_lam_bai` (đã làm, chưa làm), nhưng không ghi kết quả đúng hay sai của câu hỏi trong video. Cần ghi kết quả lần trả lời đầu.
- Cần thêm vài câu kiểm tra ở đầu buổi lớp.
- Có điểm đo này mới so được người dùng AI với người không dùng trên chính việc hiểu bài.
