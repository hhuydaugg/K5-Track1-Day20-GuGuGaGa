# AI Support Log

| Chặng | Dùng AI để làm gì (công cụ, model) | AI sai, hời hợt hoặc bỏ sót ở đâu | Chúng tôi tự sửa hay tự quyết lại điều gì |
|---|---|---|---|
| Chặng 1 (Quỳnh Anh) | Dùng AI (Antigravity / Python pandas) thống kê nhanh nhịp sử dụng từ `02_app_sessions.csv` và `04_video_events.csv`, rà soát nhận xét ảnh chụp Snoop và cấu trúc bảng Core Action Card. | Lần truy vấn đầu AI đoán nhầm tên cột thời gian là `thoi_gian` (bị `KeyError`), và số liệu nhịp ban đầu là tính trên data gốc chưa lọc tài khoản test/UAT (`N1`). | Kiểm tra lại schema thực tế (`thoi_diem_vn`), đối chiếu từng nhận xét dựa trên trải nghiệm thật của Quỳnh Anh khi dùng Preclass, ghi rõ số liệu nhịp là sơ bộ trước `N1` để Huy kiểm chứng/bổ sung thêm. |
