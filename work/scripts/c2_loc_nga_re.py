"""Chặng 2 (phần Huy): N1 lọc tài khoản, N2 người hoạt động, N5 quay lại, số đối chiếu với AI (câu 2).

Chạy từ thư mục gốc repo:  python -X utf8 work/scripts/c2_loc_nga_re.py
Ghi ra work/clean/hoc_vien.csv (chỉ mã, nhóm lớp và cờ; không có chữ người học) để cả cặp tính trên cùng một tập người.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA, OUT = ROOT / "data", ROOT / "work" / "clean"


def read(f, time_col="thoi_diem_vn"):
    d = pd.read_csv(DATA / f, encoding="utf-8-sig")
    if time_col in d:
        d["thoi_diem_vn"] = pd.to_datetime(d[time_col])
    return d


L = read("01_learners.csv")
S, V, C = read("02_app_sessions.csv"), read("04_video_events.csv"), read("05_tutor_chat.csv")
A, E = read("06_ai_classmate_messages.csv"), read("08_notebook_events.csv")
N = read("07_notebook_entries.csv", time_col="tao_luc_vn")


def pct(a, b):
    return f"{a / b:.1%}" if b else "-"


def auto(chat):
    """Tin do app tự điền khi người học bấm nút (bôi đen slide, nút sau câu trả lời sai)."""
    t = chat.cau_hoc_vien_viet.fillna("").str.strip()
    return t.str.startswith("giải thích giúp mình đoạn này trong bài giảng") | t.str.startswith("Vì sao mình chọn sai câu này")


# N1 · nhóm tài khoản bị lọc
NOI_BO = {"dev", "labcoach-k3"}   # tên nhóm lạ: đội phát triển, coach
KHONG_RO = "(không ghi)"          # không thuộc lớp nào, tạo lẻ ngoài hai đợt nhập danh sách lớp
L["ly_do_loc"] = ""
L.loc[L.nhom_lop.isin(NOI_BO), "ly_do_loc"] = "noi_bo"
L.loc[L.nhom_lop == KHONG_RO, "ly_do_loc"] = "khong_ro_lop"

# N2 · người hoạt động
# Chọn: có ít nhất một HÀNH ĐỘNG (02, 04, 05, 07, 08; bỏ 06 vì lời bạn học AI tự hiện ra)
# trong khoảng mọi file chính (02, 04, 05, 06) đều đang ghi: 07/10 → 30/11.
WIN_START, WIN_END = pd.Timestamp("2026-10-07"), pd.Timestamp("2026-12-01")
actions = pd.concat([d[["ma_hv", "thoi_diem_vn"]] for d in (S, V, C, N, E)])
in_win = actions[(actions.thoi_diem_vn >= WIN_START) & (actions.thoi_diem_vn < WIN_END)]
act_a = set(in_win.ma_hv)
# Bỏ: có bất kỳ dấu vết nào ở bất kỳ file nào (kể cả 06), trên toàn bộ data 10/09 → 30/11.
act_b = set(actions.ma_hv) | set(A.ma_hv)

L["hoat_dong"] = L.ma_hv.isin(act_a)
real = L[L.ly_do_loc == ""]
chat_win = C[(C.thoi_diem_vn >= WIN_START) & (C.thoi_diem_vn < WIN_END)]


def report_filter(name, pool):
    active = set(pool.ma_hv) & act_a
    chat = chat_win[chat_win.ma_hv.isin(active)]
    users_self = chat[~auto(chat)].ma_hv.nunique()
    print(f"  {name:42} tài khoản {len(pool):>5} · hoạt động {len(active):>4} · tin chat {len(chat):>5}"
          f" · người tự viết >=1 tin {users_self:>4} ({pct(users_self, len(active))})")


print("N1 · Lọc tài khoản (người hoạt động tính theo N2 đã chọn):")
report_filter("Không lọc", L)
report_filter("Chỉ bỏ nhóm dev", L[L.nhom_lop != "dev"])
report_filter("Bỏ dev, labcoach-k3 (nội bộ)", L[~L.nhom_lop.isin(NOI_BO)])
report_filter("Bỏ dev, labcoach-k3, (không ghi) [CHỌN]", real)
print(f"  Bị lọc: {(L.ly_do_loc == 'noi_bo').sum()} tài khoản nội bộ, {(L.ly_do_loc == 'khong_ro_lop').sum()} tài khoản không rõ lớp")
never = (~L.ma_hv.isin(act_b)).sum()
print(f"  Tài khoản không có dấu vết nào ở file nào: {never} / {len(L)} ({pct(never, len(L))})")
grp = real.groupby("nhom_lop").agg(tai_khoan=("ma_hv", "size"), hoat_dong=("hoat_dong", "sum")).sort_values("tai_khoan", ascending=False)
print("  Theo nhóm lớp sau lọc:", " · ".join(f"{g} {int(r.hoat_dong)}/{int(r.tai_khoan)} ({pct(r.hoat_dong, r.tai_khoan)})" for g, r in grp.iterrows()))

print("\nN2 · Người hoạt động (sau lọc N1):")
ids = set(real.ma_hv)
a_cnt, b_cnt = len(ids & act_a), len(ids & act_b)
print(f"  [CHỌN] hành động 02/04/05/07/08 trong 07/10-30/11: {a_cnt} người")
print(f"  [BỎ]   dấu vết bất kỳ file nào (cả 06), toàn bộ 10/09-30/11: {b_cnt} người (chênh {b_cnt - a_cnt})")
before = set(actions[actions.thoi_diem_vn < WIN_START].ma_hv)
print(f"  Trong số chênh: {len(ids & (before - act_a))} người chỉ hoạt động trước 07/10; "
      f"{len(ids & (set(A.ma_hv) - set(actions.ma_hv)))} người chỉ có dòng ở 06")
no_session = (ids & act_a) - set(S.ma_hv)
print(f"  Người hoạt động nhưng không có dòng nào ở 02 (không có phiên): {len(no_session)}")

print("\nN5 · Quay lại (người hoạt động theo N2 đã chọn, sau lọc N1):")
active_ids = sorted(ids & act_a)
n = len(active_ids)
w = in_win[in_win.ma_hv.isin(active_ids)].assign(ngay=lambda d: d.thoi_diem_vn.dt.normalize())
days = w.groupby("ma_hv").ngay.nunique().reindex(active_ids, fill_value=0)
weeks = w.assign(tuan=w.ngay.dt.to_period("W-SUN")).groupby("ma_hv").tuan.nunique().reindex(active_ids, fill_value=0)
st = S[(S.su_kien == "session_started") & S.ma_hv.isin(active_ids) & (S.thoi_diem_vn >= WIN_START) & (S.thoi_diem_vn < WIN_END)]
sess = st.groupby("ma_hv").size().reindex(active_ids, fill_value=0)
print(f"  [CHỌN] >=2 ngày có hành động: {(days >= 2).sum()} người ({pct((days >= 2).sum(), n)}) · trung vị {days.median():.0f} ngày")
print(f"  [BỎ]   >=2 lần session_started: {(sess >= 2).sum()} người ({pct((sess >= 2).sum(), n)}) · trung vị {sess.median():.0f} phiên")
print(f"  Tham khảo: >=2 tuần (T2-CN) có hành động: {(weeks >= 2).sum()} người ({pct((weeks >= 2).sum(), n)})")
print(f"  Hoạt động mà 0 session_started: {(sess == 0).sum()} người · >=2 phiên nhưng chỉ 1 ngày: {((sess >= 2) & (days == 1)).sum()} người")

print("\nĐối chiếu với AI · câu 2 (dùng trợ giảng AI), đổi tử số và mẫu số:")
cw = chat_win[chat_win.ma_hv.isin(active_ids)]
any_chat, self_chat = cw.ma_hv.nunique(), cw[~auto(cw)].ma_hv.nunique()
print(f"  >=1 tin chat (kể cả bấm nút) / người hoạt động: {any_chat}/{n} = {pct(any_chat, n)}")
print(f"  >=1 tin TỰ VIẾT / người hoạt động [CHỌN]: {self_chat}/{n} = {pct(self_chat, n)}")
print(f"  >=1 tin tự viết / mọi tài khoản sau lọc: {self_chat}/{len(real)} = {pct(self_chat, len(real))}")
print(f"  Không lọc, kể cả bấm nút, mọi thời gian / 2.115 tài khoản: {C.ma_hv.nunique()}/{len(L)} = {pct(C.ma_hv.nunique(), len(L))}")

OUT.mkdir(parents=True, exist_ok=True)
L[["ma_hv", "nhom_lop", "ly_do_loc", "hoat_dong"]].to_csv(OUT / "hoc_vien.csv", index=False, encoding="utf-8")
print(f"\nĐã ghi work/clean/hoc_vien.csv: {len(L)} dòng; người học dùng cho mọi số = ly_do_loc rỗng và hoat_dong True: {n} người")
