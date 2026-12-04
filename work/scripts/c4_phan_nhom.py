"""Chặng 4 (phần Huy): chia 588 người hoạt động thành 3 nhóm theo số đếm hành vi, so ba tính năng giữa các nhóm,
chọn 4 pro user, và vẽ phần C cho dashboard.

Chạy từ thư mục gốc repo, rồi chạy lại c2_dashboard_a.py để ghép phần C vào dashboard.png:
  python -X utf8 work/scripts/c4_phan_nhom.py
Ghi ra:
  work/dashboard/data_phan_c/nhom.csv        bảng tổng hợp theo nhóm (không có ma_hv, không có chữ người học)
  work/dashboard/phan_c_nhom.png             biểu đồ phần C
  work/4-pro-user/danh_sach_tin.csv          mã tin của 4 pro user, để model gắn nhãn A (c3_gan_nhan.py --ds)
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from c2_quynhanh import auto_mask, read_csv_dt, summarize_video_pairs  # noqa: E402  luật N3 và câu nút dùng chung

ROOT = Path(__file__).resolve().parents[2]
DASH, PRO = ROOT / "work" / "dashboard", ROOT / "work" / "4-pro-user"
WIN_START, WIN_END = pd.Timestamp("2026-10-07"), pd.Timestamp("2026-12-01")
# Ngưỡng chia nhóm. "Đều": quá trung vị 2 ngày. "Chủ động": >=5 tin tự viết (khoảng 13% người), hoặc trả lời bạn học AI
# >=2 lần, hoặc viết >=1 ý trong Sổ hiểu bài.
NGAY_DEU, TU_VIET, TRA_LOI, Y_SO = 3, 5, 2, 1
NHOM = ["Ghé qua", "Học đều", "Học chủ động"]
MAU = ["#257de0", "#f47230", "#00b894"]   # 3 ô đầu của bảng màu phân loại; đã chạy validate_palette (có nhãn số trên cột)
INK, MUTED, LINE = "#191919", "#5C6270", "#DCE1EE"

hv = pd.read_csv(ROOT / "work" / "clean" / "hoc_vien.csv", encoding="utf-8")
A = hv[hv.ly_do_loc.isna() & hv.hoat_dong].set_index("ma_hv")
assert len(A) == 588


def win(d):
    return d[d.ma_hv.isin(A.index) & (d.dt >= WIN_START) & (d.dt < WIN_END)]


S, V = win(read_csv_dt("02_app_sessions.csv")), win(read_csv_dt("04_video_events.csv"))
C_all = read_csv_dt("05_tutor_chat.csv")
C = win(C_all)
N7, N8 = win(read_csv_dt("07_notebook_entries.csv", "tao_luc_vn")), win(read_csv_dt("08_notebook_events.csv"))
P = summarize_video_pairs(V, read_csv_dt("03_videos.csv").set_index("video").do_dai_giay.to_dict())
P["done"] = P.pct_merged >= 0.80
assert P.done.sum() == 2095, "lệch N3 của Chặng 2 (2.095 cặp xem hết)"

acts = pd.concat([d[["ma_hv", "dt"]] for d in (S, V, C, N7, N8)])   # giống N2: 02, 04, 05, 07, 08
nut = auto_mask(C)
fl = V[(V.su_kien == "video_segments_flushed") & V.cac_doan_da_xem.notna()]
f = pd.DataFrame(index=A.index)
f["ngay"] = acts.assign(d=acts.dt.dt.date).groupby("ma_hv").d.nunique()
f["vid_xong"] = P[P.done].groupby("ma_hv").size()
f["tu_viet"] = C[~nut].groupby("ma_hv").size()
f["tra_loi"] = C[C.kieu == "reply"].groupby("ma_hv").size()
f["bam_nut"] = C[nut].groupby("ma_hv").size()
f["y_viet"] = N7.groupby("ma_hv").size()
f["mo_so"] = N8[N8.su_kien == "so_hieu_bai_opened"].groupby("ma_hv").size()
f["doan_phat"] = fl.groupby("ma_hv").size()
f["doan_an"] = fl[(fl.ly_do_ghi == "hidden") | (fl.so_lan_chuyen_tab.fillna(0) > 0)].groupby("ma_hv").size()
f = f.fillna(0).astype(int)
assert f.ngay.min() >= 1   # người hoạt động nào cũng có ít nhất 1 ngày

deu = f.ngay >= NGAY_DEU
chu_dong = (f.tu_viet >= TU_VIET) | (f.tra_loi >= TRA_LOI) | (f.y_viet >= Y_SO)
f["nhom"] = np.select([~deu, ~chu_dong], NHOM[:2], NHOM[2])
f["lop"] = A.nhom_lop


def pct(a, b):
    return round(a / b * 100, 1) if b else np.nan


rows = []
for g in NHOM:
    d = f[f.nhom == g]
    rows.append({
        "nhom": g, "so_nguoi": len(d), "pct_nguoi": pct(len(d), len(f)),
        "pct_lop_level_3_4": pct((d.lop == "AI20K Level 3-4").sum(), len(d)),
        "ngay_trung_vi": d.ngay.median(),                                          # dùng để chia nhóm
        "pct_co_video_xong": pct((d.vid_xong > 0).sum(), len(d)),
        "video_xong_trung_vi": d.vid_xong.median(), "video_xong_tb": round(d.vid_xong.mean(), 1),
        "pct_doan_phat_khi_an_tab": pct(d.doan_an.sum(), d.doan_phat.sum()),
        "pct_co_tin_tu_viet": pct((d.tu_viet > 0).sum(), len(d)),                # dùng để chia nhóm
        "tin_tu_viet_tb": round(d.tu_viet.mean(), 1), "tra_loi_ai_tb": round(d.tra_loi.mean(), 1),
        "pct_tin_la_cau_nut": pct(d.bam_nut.sum(), d.bam_nut.sum() + d.tu_viet.sum()),
        "pct_mo_so": pct((d.mo_so > 0).sum(), len(d)),
        "pct_viet_y_so": pct((d.y_viet > 0).sum(), len(d)),                       # dùng để chia nhóm
    })
bang = pd.DataFrame(rows)
(DASH / "data_phan_c").mkdir(exist_ok=True)
bang.to_csv(DASH / "data_phan_c" / "nhom.csv", index=False, encoding="utf-8")
print(bang.T.to_string())

pro = f[f.nhom == "Học chủ động"]
print("\nNhóm chủ động theo lớp:", pro.lop.value_counts().to_dict())
print("Vào nhóm chủ động nhờ: tự viết", int((pro.tu_viet >= TU_VIET).sum()), "· trả lời AI", int((pro.tra_loi >= TRA_LOI).sum()),
      "· viết sổ", int((pro.y_viet >= Y_SO).sum()), "· chỉ nhờ sổ", int(((pro.tu_viet < TU_VIET) & (pro.tra_loi < TRA_LOI)).sum()))
print("Người chủ động có >1/2 đoạn video phát khi ẩn tab:", int((pro.doan_an > pro.doan_phat / 2).sum()))

# 4 pro user: 3 người tự viết nhiều tin nhất, và người viết nhiều ý nhất trong Sổ hiểu bài (hai nhánh của định nghĩa)
chon = list(pro.tu_viet.nlargest(3).index)
chon.append(pro.drop(chon).y_viet.idxmax())
assert len(set(chon)) == 4 and A.loc[chon, "ly_do_loc"].isna().all()
print("\n4 pro user:")
print(f.loc[chon, ["lop", "ngay", "vid_xong", "tu_viet", "tra_loi", "bam_nut", "y_viet", "doan_an", "doan_phat"]].to_string())
PRO.mkdir(exist_ok=True)
tin = C_all[C_all.ma_hv.isin(chon)].sort_values("ma_tin")          # toàn bộ hội thoại, không cắt theo khoảng đo
tin[["ma_tin"]].to_csv(PRO / "danh_sach_tin.csv", index=False, encoding="utf-8")
pd.Series(chon, name="ma_hv").to_csv(PRO / "pro_user.csv", index=False, encoding="utf-8")
print(f"{len(tin)} tin của 4 pro user → work/4-pro-user/danh_sach_tin.csv")


# ---------- Biểu đồ phần C, trải hết bề ngang dashboard để ghép 1:1 ----------
def vn(x):
    return f"{x:.1f}".replace(".", ",")


W, H = 26.85, 5.6
fig = plt.figure(figsize=(W, H), dpi=100, facecolor="white")
fig.text(0.4 / W, 1 - 0.2 / H, "Ba nhóm người học theo số đếm hành vi (588 người hoạt động, 07/10–30/11)",
         va="top", fontsize=18, weight="bold", color=INK)
fig.text(0.4 / W, 1 - 0.65 / H,
         f"Ghé qua: ≤{NGAY_DEU - 1} ngày có hoạt động · Học đều: ≥{NGAY_DEU} ngày · Học chủ động: ≥{NGAY_DEU} ngày và "
         f"(≥{TU_VIET} tin tự viết, hoặc trả lời bạn học AI ≥{TRA_LOI} lần, hoặc viết ≥{Y_SO} ý trong Sổ hiểu bài)",
         va="top", fontsize=13, color=MUTED)
PANEL = [("Số người", "pct_nguoi", "% trên 588 người", lambda r: f"{r.so_nguoi} ({vn(r.pct_nguoi)}%)"),
         ("Video", "pct_co_video_xong", "% người có ≥1 video xem hết (N3)", lambda r: f"{vn(r.pct_co_video_xong)}%"),
         ("Trợ giảng AI", "pct_co_tin_tu_viet", "% người có ≥1 tin tự viết · dùng để chia nhóm", lambda r: f"{vn(r.pct_co_tin_tu_viet)}%"),
         ("Sổ hiểu bài", "pct_viet_y_so", "% người viết ≥1 ý · dùng để chia nhóm", lambda r: f"{vn(r.pct_viet_y_so)}%")]
PW, GAPX, TOP, PH = 5.9, 0.6, 1.75, 3.0
for i, (ten, col, phu, nhan) in enumerate(PANEL):
    x0 = 0.6 + i * (PW + GAPX)
    fig.text(x0 / W, 1 - (TOP - 0.05) / H, ten, va="bottom", fontsize=14, weight="bold", color=INK)
    fig.text(x0 / W, 1 - (TOP + 0.05) / H, phu, va="top", fontsize=11.5, color=MUTED)
    ax = fig.add_axes([x0 / W, 1 - (TOP + 0.55 + PH) / H, PW / W, PH / H])
    ax.bar(range(3), bang[col], width=0.62, color=MAU)
    for k, r in enumerate(bang.itertuples()):
        ax.text(k, getattr(r, col) + 2, nhan(r), ha="center", va="bottom", fontsize=12, weight="bold", color=INK)
    ax.set_ylim(0, 112)
    ax.set_yticks([])
    ax.set_xticks(range(3), NHOM, fontsize=12, color=INK)
    ax.tick_params(length=0)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(LINE)
fig.savefig(DASH / "phan_c_nhom.png", facecolor="white")
print("Đã ghi work/dashboard/phan_c_nhom.png và data_phan_c/nhom.csv")
