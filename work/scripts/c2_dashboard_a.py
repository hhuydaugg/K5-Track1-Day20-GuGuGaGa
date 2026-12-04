"""Chặng 2 (phần Huy): 6 thẻ KPI phần A và ảnh dashboard/dashboard.png (phần A + phần B + B4 của Chặng 3 + phần C của Chặng 4).

Chạy từ thư mục gốc repo:  python -X utf8 work/scripts/c2_dashboard_a.py
Dùng chung tập người work/clean/hoc_vien.csv (588 người hoạt động, 07/10–30/11) và luật "xem hết" N3 của
Quỳnh Anh (import hàm gộp đoạn từ c2_quynhanh.py: đoạn duy nhất đã phát / do_dai_giay >= 80%).
Chỉ ghi bảng đã tổng hợp ra work/dashboard/data_phan_a/ (không có ma_hv, không có chữ người học).
"""
import sys
import textwrap
from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent))
from c2_quynhanh import parse_intervals, merge_intervals, auto_mask  # noqa: E402  luật N3 dùng chung

ROOT = Path(__file__).resolve().parents[2]
DATA, DASH = ROOT / "data", ROOT / "work" / "dashboard"
OUT_A = DASH / "data_phan_a"
WIN_START, WIN_END, LAUNCH = pd.Timestamp("2026-10-07"), pd.Timestamp("2026-12-01"), pd.Timestamp("2026-11-17")
DONE = 0.80


def read(f, time_col="thoi_diem_vn"):
    d = pd.read_csv(DATA / f, encoding="utf-8-sig")
    if time_col in d:
        d["dt"] = pd.to_datetime(d[time_col])
    return d


def in_win(d):
    return d[(d.dt >= WIN_START) & (d.dt < WIN_END)]


def week(s):
    return s.dt.to_period("W-SUN")   # tuần thứ 2 → chủ nhật


def p(a, b):
    """Tỉ lệ kiểu Việt: 31,7%."""
    return f"{a / b:.1%}".replace(".", ",") if b else "–"


def n(x):
    """Số nguyên kiểu Việt: 12.129."""
    return f"{int(x):,}".replace(",", ".")


hv = pd.read_csv(ROOT / "work" / "clean" / "hoc_vien.csv", encoding="utf-8")
active = set(hv[(hv.ly_do_loc.isna()) & hv.hoat_dong].ma_hv)
assert len(active) == 588, len(active)

S, V3, V = read("02_app_sessions.csv"), read("03_videos.csv"), read("04_video_events.csv")
C, N7, N8 = read("05_tutor_chat.csv"), read("07_notebook_entries.csv", "tao_luc_vn"), read("08_notebook_events.csv")
dur = V3.set_index("video").do_dai_giay.to_dict()
V = in_win(V[V.ma_hv.isin(active)])
C = in_win(C[C.ma_hv.isin(active)])

# Lúc mỗi cặp người × video lần đầu đạt ngưỡng N3: cộng dồn các đoạn theo thời gian, gộp đoạn trùng
pairs = []
for (u, vid), g in V.groupby(["ma_hv", "video"]):
    d = dur.get(vid)
    if not d or pd.isna(d) or d <= 0:
        continue
    done_at, iv = pd.NaT, []
    for _, r in g[g.su_kien == "video_segments_flushed"].sort_values("dt").iterrows():
        iv += parse_intervals(pd.Series([r.cac_doan_da_xem]))
        if sum(b - a for a, b in merge_intervals(list(iv), cap=d)) / d >= DONE:
            done_at = r["dt"]   # r.dt sẽ gọi accessor .dt của Series
            break
    pairs.append((u, vid, g.dt.min(), done_at))
P = pd.DataFrame(pairs, columns=["ma_hv", "video", "first_dt", "done_at"])
P["done"] = P.done_at.notna()
assert (len(P), P.done.sum()) == (4930, 2095), "lệch N3 của Quỳnh Anh (2.095/4.930)"

# Ngày bắt đầu = hành động đầu tiên trong khoảng đo (02, 04, 05, 07, 08), giống N2
acts = pd.concat([in_win(d[d.ma_hv.isin(active)])[["ma_hv", "dt"]] for d in (S, V, C, N7, N8)])
start = acts.groupby("ma_hv").dt.min()

# Hành vi học tính là quay lại (bảng metric, retention): phát video, tin tự viết, viết hoặc ôn sổ
learn = pd.concat([
    V[(V.su_kien == "video_segments_flushed") & V.cac_doan_da_xem.notna()][["ma_hv", "dt"]],
    C[~auto_mask(C)][["ma_hv", "dt"]],
    in_win(N7[N7.ma_hv.isin(active)])[["ma_hv", "dt"]],
    in_win(N8[N8.ma_hv.isin(active) & N8.su_kien.isin(["so_hieu_bai_reviewed", "so_hieu_bai_nghe_lai", "so_hieu_bai_on_tap_clicked"])])[["ma_hv", "dt"]],
])

rows = []  # (thẻ, số, định nghĩa một dòng, so với, mẫu số, loại)

# 1 · North Star: số người hoàn thành thực chất >=1 video trong tuần
weeks = pd.period_range(WIN_START, WIN_END - pd.Timedelta(days=1), freq="W-SUN")
ns = P[P.done].assign(w=lambda d: week(d.done_at)).groupby("w").ma_hv.nunique().reindex(weeks, fill_value=0)
w_last, w_prev = pd.Period("2026-11-29", "W-SUN"), pd.Period("2026-11-22", "W-SUN")
peak = ns.idxmax()
rows.append(("North Star · người xem xong ≥1 video / tuần", f"{ns[w_last]} người",
             "Số người có ≥1 video đạt N3 (đoạn đã phát, gộp trùng, ≥80% độ dài) trong tuần 23–29/11",
             f"Tuần 16–22/11: {ns[w_prev]} người · đỉnh {ns[peak]} người tuần {peak.start_time:%d}–{peak.end_time:%d/%m}",
             "588 người hoạt động; đếm người, không đếm lượt", "Outcome"))

# 2 · Activation: hoàn thành >=1 video trong 7 ngày kể từ ngày bắt đầu (người bắt đầu đến 23/11)
first_done = P[P.done].groupby("ma_hv").done_at.min()
st = start[start < pd.Timestamp("2026-11-24")]
act7 = first_done.reindex(st.index) < st + pd.Timedelta(days=7)
# So sánh theo lớp, không theo tháng: tháng 10 gần như chỉ có 3A/3B, tháng 11 là Level 3-4 (xem insight 2)
LOP = hv.set_index("ma_hv").nhom_lop
main_st = st.index.map(LOP) == "AI20K Level 3-4"
rows.append(("Activation · xem xong video trong 7 ngày đầu", p(act7.sum(), len(st)),
             "Trong 7 ngày kể từ hành động đầu tiên trong app, có ≥1 video đạt N3",
             f"Lớp Level 3-4: {p(act7[main_st].sum(), main_st.sum())} ({act7[main_st].sum()}/{main_st.sum()}) · "
             f"các lớp khác: {p(act7[~main_st].sum(), (~main_st).sum())} ({act7[~main_st].sum()}/{(~main_st).sum()})",
             f"{len(st)} người bắt đầu 07/10–23/11 (đủ 7 ngày để quan sát)", "Outcome"))

# 3 · Retention theo tuần: cohort = tuần của hành động đầu tiên; quay lại = có hành vi học ở tuần +1 / +2
w0 = week(start)
lw = learn.assign(w=week(learn.dt)).groupby("ma_hv").w.apply(set)


def retained(k, last_w0):
    coh = w0[w0 <= pd.Period(last_w0, "W-SUN")]
    return sum(1 for u, w in coh.items() if (w + k) in lw.get(u, set())), len(coh)


r1, c1 = retained(1, "2026-11-22")
r2, c2 = retained(2, "2026-11-15")
rows.append(("Retention · quay lại học ở tuần +1", p(r1, c1),
             "Có hành vi học (phát video, tin tự viết, viết hoặc ôn sổ) ở tuần ngay sau tuần bắt đầu",
             f"Tuần +2: {p(r2, c2)} ({r2}/{c2})", f"{c1} người bắt đầu từ 07/10 đến hết 22/11", "Outcome"))

# 4 · Hoàn thành video theo cặp người × video
main_p = P.ma_hv.map(LOP) == "AI20K Level 3-4"
rows.append(("Xem video · cặp người × video xem xong", p(P.done.sum(), len(P)),
             "Cặp người × video đạt N3, chia cho mọi cặp đã mở video",
             f"Lớp Level 3-4: {p(P[main_p].done.sum(), main_p.sum())} · các lớp khác: {p(P[~main_p].done.sum(), (~main_p).sum())}",
             f"{n(len(P))} cặp người × video", "Outcome (gần đúng)"))


# 5 · Trợ giảng AI: người hoạt động có >=1 tin tự viết
def self_rate(lo, hi):
    ppl = set(acts[(acts.dt >= lo) & (acts.dt < hi)].ma_hv)
    wr = set(C[(C.dt >= lo) & (C.dt < hi) & ~auto_mask(C)].ma_hv) & ppl
    return len(wr), len(ppl)


s_all, p_all = self_rate(WIN_START, WIN_END)
s_b, p_b = self_rate(WIN_START, LAUNCH)
s_a, p_a = self_rate(LAUNCH, WIN_END)
rows.append(("Trợ giảng AI · người tự viết câu hỏi", p(s_all, p_all),
             "Có ≥1 tin tự gõ cho Snoop; bỏ tin app tự điền khi bấm nút",
             f"07/10–16/11: {p(s_b, p_b)} ({s_b}/{p_b}) · 17–30/11: {p(s_a, p_a)} ({s_a}/{p_a})",
             f"{p_all} người hoạt động", "Output"))

# 6 · Chỉ số canh chừng: đoạn phát khi tab ẩn hoặc đã chuyển tab
fl = V[(V.su_kien == "video_segments_flushed") & V.cac_doan_da_xem.notna()]
bg = (fl.ly_do_ghi == "hidden") | (fl.so_lan_chuyen_tab.fillna(0) > 0)
bef = fl.dt < LAUNCH
rows.append(("Canh chừng · video phát khi tab ẩn", p(bg.sum(), len(bg)),
             "Lần ghi đoạn đã phát có ly_do_ghi = hidden hoặc có chuyển tab; thấp là tốt",
             f"07/10–16/11: {p(bg[bef].sum(), bef.sum())} · 17–30/11: {p(bg[~bef].sum(), (~bef).sum())}",
             f"{n(len(fl))} lần ghi đoạn đã phát", "Output (guardrail)"))

K = pd.DataFrame(rows, columns=["the", "so", "dinh_nghia", "so_voi", "mau_so", "loai"])
OUT_A.mkdir(parents=True, exist_ok=True)
K.to_csv(OUT_A / "kpi.csv", index=False, encoding="utf-8")
ns_df = ns.rename_axis("tuan").reset_index(name="nguoi_hoan_thanh")
ns_df["tuan"] = [f"{a:%d/%m}–{b:%d/%m}" if a.date() != b.date() else f"{a:%d/%m}"
                 for a, b in ((max(w.start_time, WIN_START), min(w.end_time, WIN_END - pd.Timedelta(days=1))) for w in ns_df.tuan)]
ns_df.to_csv(OUT_A / "north_star_theo_tuan.csv", index=False, encoding="utf-8")
# Insight 2: tài khoản, người hoạt động và North Star theo tuần, tách theo lớp
d = P[P.done]
ns_lop = (d.groupby([d.ma_hv.map(LOP).rename("nhom_lop"), week(d.done_at).rename("w")]).ma_hv.nunique()
          .unstack(fill_value=0).reindex(columns=weeks, fill_value=0))
ns_lop.columns = ["ns_" + t for t in ns_df.tuan]
lop = (hv[hv.ly_do_loc.isna()].groupby("nhom_lop").agg(tai_khoan=("ma_hv", "size"), hoat_dong=("hoat_dong", "sum"))
       .join(ns_lop).fillna(0).astype(int).sort_values("tai_khoan", ascending=False))
lop.to_csv(OUT_A / "theo_lop.csv", encoding="utf-8")
print(lop.to_string())
for r in rows:
    print(f"- {r[0]}: {r[1]} | so với: {r[3]} | mẫu số: {r[4]}")
print("North Star theo tuần:", ", ".join(f"{t} {v}" for t, v in ns_df.values))

# ---------- Ảnh: A (6 thẻ + North Star theo tuần), B (ảnh tổng hợp của Quỳnh Anh + B4 của Chặng 3), C (Chặng 4) ----------
INK, MUTED, ACCENT, DIM, LINE = "#191919", "#5C6270", "#257de0", "#B8CBE6", "#DCE1EE"
img = plt.imread(DASH / "phan_b_tong_hop.png")
img4 = plt.imread(DASH / "phan_b_4_ai_muc_chu_dong.png")   # vẽ bằng c3_doc_ket_qua.py
img_c = plt.imread(DASH / "phan_c_nhom.png")               # vẽ bằng c4_phan_nhom.py
W_IN = 26.85
B_IN = img.shape[0] / img.shape[1] * W_IN    # chiều cao ảnh phần B khi trải hết bề ngang
B_TOP = 9.65                                  # mọi vị trí dưới đây tính bằng inch từ mép trên
B4_TOP = B_TOP + B_IN + 0.3
B4_IN = img4.shape[0] / img4.shape[1] * W_IN
C_TOP = B4_TOP + B4_IN + 0.85
C_IN = img_c.shape[0] / img_c.shape[1] * W_IN
H_IN = C_TOP + C_IN + 0.3
fig = plt.figure(figsize=(W_IN, H_IN), dpi=100, facecolor="white")


def fx(x_in):
    return x_in / W_IN


def fy(y_in):
    return 1 - y_in / H_IN


def axes_in(x, y, w, h):
    """Ô vẽ đặt theo inch: (x, y) là góc trên trái."""
    return fig.add_axes([fx(x), fy(y + h), w / W_IN, h / H_IN])


def ftext(x, y, s, **kw):
    fig.text(fx(x), fy(y), s, va="top", color=kw.pop("color", INK), **kw)


ftext(0.4, 0.3, "Preclass · Dashboard sản phẩm · 07/10–30/11/2026 · 588 người học hoạt động sau lọc", fontsize=24, weight="bold")
ftext(0.4, 0.8, "Câu hỏi của sếp: sản phẩm có giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?",
      fontsize=14, color=MUTED)
ftext(0.4, 1.35, "A · Tổng quan", fontsize=19, weight="bold", color=ACCENT)

CW, CH, GAP, TOP = 5.7, 3.15, 0.3, 1.95      # thẻ: rộng, cao, khoảng cách, mép trên (inch)
LH = 10.5 * 1.4 / 72                          # chiều cao một dòng chữ 10.5pt (inch)
for i, r in enumerate(rows):
    ax = axes_in(0.4 + (i % 3) * (CW + GAP), TOP + (i // 3) * (CH + GAP), CW, CH)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color(LINE)
    ax.text(0.3 / CW, 1 - 0.25 / CH, r[0], fontsize=13, weight="bold", color=INK, va="top", transform=ax.transAxes)
    ax.text(0.3 / CW, 1 - 0.65 / CH, r[1], fontsize=34, weight="bold", color=INK, va="top", transform=ax.transAxes)
    y = 1.5
    for txt, col in ((r[2], INK), ("So với: " + r[3], INK), (f"Mẫu số: {r[4]} · {r[5]}", MUTED)):
        lines = textwrap.wrap(txt, 64)   # shortcut: ngắt theo số ký tự, đủ cho font mặc định ở 10.5pt
        ax.text(0.3 / CW, 1 - y / CH, "\n".join(lines), fontsize=10.5, color=col, va="top",
                transform=ax.transAxes, linespacing=1.4)
        y += LH * len(lines) + 0.18

NX = 0.4 + 3 * (CW + GAP) + 0.2
ftext(NX, TOP, "North Star theo tuần", fontsize=13, weight="bold")
ftext(NX, TOP + 0.3, "Số người có ≥1 video đạt N3 trong tuần. Cột đậm: tuần đủ ngày gần nhất (23–29/11)", fontsize=10.5, color=MUTED)
axn = axes_in(NX + 0.4, TOP + 0.9, W_IN - NX - 0.8, 5.0)
last = f"{w_last.start_time:%d/%m}–{w_last.end_time:%d/%m}"
axn.bar(range(len(ns_df)), ns_df.nguoi_hoan_thanh, width=0.8,
        color=[ACCENT if t == last else DIM for t in ns_df.tuan])
for k in (int(ns_df.nguoi_hoan_thanh.idxmax()), int(ns_df.index[ns_df.tuan == last][0])):
    v = ns_df.nguoi_hoan_thanh[k]
    axn.text(k, v + 2, str(v), ha="center", va="bottom", fontsize=11, color=INK, weight="bold")
labels = [t if "–" in t else f"{t} (1 ngày)" for t in ns_df.tuan]
axn.set_xticks(range(len(ns_df)), labels, rotation=40, ha="right", fontsize=10, color=MUTED)
axn.tick_params(axis="y", labelsize=10, colors=MUTED, length=0)
axn.grid(axis="y", color=LINE, linewidth=0.8)
axn.set_axisbelow(True)
axn.spines[["top", "right", "left"]].set_visible(False)
axn.spines["bottom"].set_color(LINE)

ftext(0.4, B_TOP - 0.55, "B · Theo tính năng", fontsize=19, weight="bold", color=ACCENT)
axb = axes_in(0, B_TOP, W_IN, B_IN)
axb.imshow(img); axb.axis("off")
axb4 = axes_in(0, B4_TOP, W_IN, B4_IN)
axb4.imshow(img4); axb4.axis("off")
ftext(0.4, B4_TOP + B4_IN + 0.25, "C · Phân nhóm người dùng", fontsize=19, weight="bold", color=ACCENT)
axc = axes_in(0, C_TOP, W_IN, C_IN)
axc.imshow(img_c); axc.axis("off")
fig.savefig(DASH / "dashboard.png", facecolor="white")
print("Đã ghi work/dashboard/dashboard.png và work/dashboard/data_phan_a/")
