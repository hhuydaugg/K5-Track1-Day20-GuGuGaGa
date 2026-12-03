"""Chặng 1 · Quan sát nhịp từ data (02, 04). Chỉ đọc data/, không lọc tài khoản (việc lọc làm ở Chặng 2, N1).

Chạy từ thư mục gốc repo:  python -X utf8 work/scripts/c1_nhip.py
"""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data"
read = lambda f: pd.read_csv(DATA / f, encoding="utf-8-sig", parse_dates=["thoi_diem_vn"])
THU = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]

sess = read("02_app_sessions.csv")
vid = read("04_video_events.csv")

# 1. Người học vào app ngày nào, giờ nào: chỉ đếm sự kiện session_started (mở một phiên dùng app)
st = sess[sess.su_kien == "session_started"]
print(f"session_started: {len(st)} phiên, {st.ma_hv.nunique()} người, {st.thoi_diem_vn.min():%d/%m} → {st.thoi_diem_vn.max():%d/%m}")
by_day = st.thoi_diem_vn.dt.day_of_week.value_counts().sort_index()
print("Theo thứ trong tuần (% phiên):", " · ".join(f"{THU[d]} {n / len(st):.0%}" for d, n in by_day.items()))
by_hour = st.thoi_diem_vn.dt.hour.value_counts().sort_index()
top_hours = by_hour.sort_values(ascending=False).head(4)
print("4 khung giờ đông nhất:", " · ".join(f"{h}h {n / len(st):.0%}" for h, n in top_hours.items()))
print("Theo buổi:", " · ".join(f"{name} {by_hour[(by_hour.index >= a) & (by_hour.index < b)].sum() / len(st):.0%}"
                           for name, a, b in [("0–6h", 0, 6), ("6–12h", 6, 12), ("12–18h", 12, 18), ("18–24h", 18, 24)]))

# 2. Nội dung ngày học N được xem vào những ngày nào: dùng video_opened ở file 04
op = vid[vid.su_kien == "video_opened"].assign(ngay=lambda d: d.thoi_diem_vn.dt.normalize())
rows = []
for n, g in op.groupby("ngay_hoc"):
    days = g.ngay.value_counts()
    peak = days.idxmax()
    near = g.ngay.between(peak - pd.Timedelta(days=1), peak + pd.Timedelta(days=1)).mean()
    rows.append((int(n), len(g), g.ma_hv.nunique(), f"{peak:%a %d/%m}", f"{days.max() / len(g):.0%}", f"{near:.0%}", g.ngay.nunique()))
t = pd.DataFrame(rows, columns=["ngay_hoc", "luot_mo", "so_nguoi", "ngay_dinh", "%_o_ngay_dinh", "%_trong_±1_ngay", "so_ngay_co_xem"])
print("\nNội dung từng ngày học được mở vào ngày nào (video_opened):")
print(t.to_string(index=False))
print(f"Trung vị % lượt mở nằm trong ±1 ngày quanh ngày đỉnh: {t['%_trong_±1_ngay'].str.rstrip('%').astype(int).median():.0f}%")

# 3. Mỗi người vào app bao nhiêu ngày, cách nhau bao lâu (ngày có session_started)
d = st.assign(ngay=st.thoi_diem_vn.dt.normalize()).drop_duplicates(["ma_hv", "ngay"]).sort_values(["ma_hv", "ngay"])
per = d.groupby("ma_hv").ngay.agg(["count", lambda s: s.diff().dt.days.median()])
per.columns = ["so_ngay", "khoang_cach_trung_vi"]
print(f"\nSố ngày có mở phiên mỗi người: trung vị {per.so_ngay.median():.0f}, "
      f"{(per.so_ngay == 1).mean():.0%} người chỉ có 1 ngày, {(per.so_ngay >= 5).mean():.0%} người có từ 5 ngày")
multi = per[per.so_ngay >= 2]
print(f"Người có ≥2 ngày: khoảng cách trung vị giữa hai ngày vào app = {multi.khoang_cach_trung_vi.median():.1f} ngày")
