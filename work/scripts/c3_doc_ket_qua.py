"""Chặng 3 · Đọc kết quả: tin theo mức chủ động trên mẫu 300 (labels.csv), tách người nhắn nhiều và nhắn ít,
số cho thẻ "dùng trợ giảng AI", và biểu đồ B4 cho dashboard.

Chạy từ thư mục gốc repo (sau c3_gan_nhan.py ... ep_nut), rồi chạy lại c2_dashboard_a.py để ghép vào dashboard.png:
  python -X utf8 work/scripts/c3_doc_ket_qua.py
Chỉ ghi bảng đã tổng hợp, không chép chữ người học.
"""
import sys
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from c3_gan_nhan import LAB, ROOT, WIN_END, WIN_START, chat, la_cau_nut  # noqa: E402

DASH = ROOT / "work" / "dashboard"
MUC = {"coc_loc": 0, "ngoai_bai": 0, "bam_nut": 1, "dap_ngan": 1, "tu_hoi": 2, "hoi_sau": 3, "neu_y_rieng": 4}
TEN = ["Mức 0 · không về bài", "Mức 1 · bị động", "Mức 2 · chủ động", "Mức 3 · đào sâu", "Mức 4 · kiến tạo"]
MAU = ["#84b9f3", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]   # một hue xanh, sáng→đậm; đã qua validate_palette --ordinal
INK, MUTED, LINE = "#191919", "#5C6270", "#DCE1EE"
NGUONG = 10   # "nhắn nhiều" = hơn 10 tin trong khung, tức 25% người nhắn nhiều nhất

c = chat()
hv = pd.read_csv(ROOT / "work" / "clean" / "hoc_vien.csv", encoding="utf-8")
active = set(hv[hv.ly_do_loc.isna() & hv.hoat_dong].ma_hv)
khung = c[c.ma_hv.isin(active) & (c.dt >= WIN_START) & (c.dt < WIN_END)]
so_tin = khung.groupby("ma_hv").size()
assert so_tin.quantile(0.75) == NGUONG, so_tin.quantile(0.75)

lab = pd.read_csv(LAB / "labels.csv", encoding="utf-8").merge(
    c[["ma_tin", "ma_hv", "cau_hoc_vien_viet"]], on="ma_tin", how="left", validate="1:1")
assert len(lab) == 300 and lab.ma_hv.notna().all()
lab["muc"] = lab.nhan_A.map(MUC)
assert lab.muc.notna().all()
lab["nut"] = la_cau_nut(lab.cau_hoc_vien_viet)
assert (lab[lab.nut].nhan_A == "bam_nut").all(), "chưa chạy ep_nut cho labels.csv"
lab["nhieu"] = lab.ma_hv.map(so_tin) > NGUONG

NHOM = [("Tất cả", lab), (f"Người nhắn ≤{NGUONG} tin", lab[~lab.nhieu]), (f"Người nhắn >{NGUONG} tin", lab[lab.nhieu])]
bang = pd.DataFrame([{"nhom": g, "so_nguoi": d.ma_hv.nunique(), "so_tin": len(d),
                      **{f"muc_{k}_tin": int(d.muc.eq(k).sum()) for k in range(5)},
                      **{f"muc_{k}_pct": round(d.muc.eq(k).mean() * 100, 1) for k in range(5)}} for g, d in NHOM])
bang.to_csv(DASH / "data_phan_b" / "ai_muc_chu_dong.csv", index=False, encoding="utf-8")
print(bang.to_string(index=False))

tu_go = lab[~lab.nut]
lac = int(tu_go.muc.eq(0).sum())
print(f"\nThẻ 'dùng trợ giảng AI': {len(tu_go)} tin tự gõ (không khớp khuôn nút), "
      f"{lac} tin ({lac / len(tu_go):.1%}) là coc_loc hoặc ngoai_bai")
print(f"Người nhắn trong khung: {len(so_tin)}; ngưỡng nhắn nhiều >{NGUONG} tin (phân vị 75%)")


def vn(x):
    return f"{x:.0f}" if x == int(x) else f"{x:.1f}".replace(".", ",")


# ---------- Biểu đồ B4, trải hết bề ngang dashboard (26,85 inch) để ghép 1:1 ----------
W, H = 26.85, 5.3
fig = plt.figure(figsize=(W, H), dpi=100, facecolor="white")
AX_X, AX_W, AX_Y, AX_H = 4.6, 12.6, 1.75, 3.0    # inch, (x, y) là góc trên trái
ax = fig.add_axes([AX_X / W, 1 - (AX_Y + AX_H) / H, AX_W / W, AX_H / H])
fig.text((AX_X + AX_W / 2) / W, 1 - 0.25 / H, "B4 · Trợ giảng AI: người học nhắn ở mức chủ động nào (mẫu 300 tin, nhãn model)",
         ha="center", va="top", fontsize=18, weight="bold", color=INK)

x = AX_X                                          # chú thích: ô màu + tên mức, một hàng trên các thanh
for k in range(5):
    fig.patches.append(plt.Rectangle((x / W, 1 - 1.17 / H), 0.28 / W, 0.28 / H, color=MAU[k], transform=fig.transFigure))
    fig.text((x + 0.4) / W, 1 - 1.03 / H, TEN[k], va="center", fontsize=14, color=INK)
    x += 2.9


def chu_tren(hexc):
    """Chữ trong ô màu: đen hay trắng, chọn bên có tương phản cao hơn."""
    r, g, b = (int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5))
    lum = sum(w * (v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4) for w, v in zip((0.2126, 0.7152, 0.0722), (r, g, b)))
    return INK if (lum + 0.05) / 0.0623 > 1.05 / (lum + 0.05) else "white"   # 0.0623 = độ sáng của INK + 0.05


for i, row in bang.iterrows():
    left = 0
    for k in range(5):
        v = row[f"muc_{k}_pct"]
        ax.barh(i, v, left=left, height=0.62, color=MAU[k], edgecolor="white", linewidth=2)
        if v >= 5:   # ô hẹp hơn 5% thì không ghi số, xem bảng ai_muc_chu_dong.csv
            ax.text(left + v / 2, i, f"{v:.0f}%", ha="center", va="center", fontsize=14, weight="bold", color=chu_tren(MAU[k]))
        left += v
ax.set_yticks(range(len(bang)), [f"{r.nhom}\n{r.so_nguoi} người · {r.so_tin} tin" if r.nhom != "Tất cả" else f"Tất cả\n{r.so_tin} tin"
                                 for r in bang.itertuples()], fontsize=14, color=INK)
ax.invert_yaxis()
ax.set_xlim(0, 100)
ax.set_xticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"], fontsize=13, color=MUTED)
ax.tick_params(length=0)
for s in ax.spines.values():
    s.set_visible(False)

t, it, nhieu = bang.iloc[0], bang.iloc[1], bang.iloc[2]
ghi = [
    f"{int(lab.nut.sum())}/300 tin là câu app tự điền khi bấm nút. Bị động cộng chủ động (tự hỏi) chiếm "
    f"{vn(round(lab.muc.isin([1, 2]).mean() * 100, 1))}%, đào sâu và kiến tạo chỉ "
    f"{vn(round(lab.muc.isin([3, 4]).mean() * 100, 1))}%.",   # tính từ số tin, không cộng hai số đã làm tròn
    f"Người nhắn >{NGUONG} tin (25% người nhắn nhiều nhất) có nhiều tin bị động hơn ({vn(nhieu.muc_1_pct)}% so với "
    f"{vn(it.muc_1_pct)}%), mức đào sâu gần như nhau ({vn(nhieu.muc_3_pct)}% so với {vn(it.muc_3_pct)}%).",
    "Nhãn do model gắn, chỉ khớp nhãn tay 3/30 tin: đọc như ước lượng thô. Mỗi tỷ lệ có sai số khoảng ±6 đến ±9 điểm %.",
]
NX, y = AX_X + AX_W + 0.9, 1.7
fig.text(NX / W, 1 - y / H, "Đọc nhanh", va="top", fontsize=15, weight="bold", color=INK)
y += 0.5
for s in ghi:
    lines = textwrap.wrap(s, 64)   # shortcut: ngắt theo số ký tự, đủ cho font mặc định ở 14pt
    fig.text(NX / W, 1 - y / H, "• " + "\n  ".join(lines), va="top", fontsize=14, color=INK, linespacing=1.35)
    y += 14 * 1.35 / 72 * len(lines) + 0.2

fig.savefig(DASH / "phan_b_4_ai_muc_chu_dong.png", facecolor="white")
print("Đã ghi work/dashboard/phan_b_4_ai_muc_chu_dong.png và data_phan_b/ai_muc_chu_dong.csv")
