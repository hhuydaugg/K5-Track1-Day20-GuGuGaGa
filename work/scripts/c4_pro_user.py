"""Chặng 4: số liệu chân dung hành vi của 4 pro user (chọn ở c4_phan_nhom.py), nhãn A cho mọi tin của họ
(work/4-pro-user/labels.csv, gắn bằng c3_gan_nhan.py --ds ... rồi ep_nut), và file để người đọc log.

Chạy từ thư mục gốc repo:
  python -X utf8 work/scripts/c4_pro_user.py <thư mục ngoài repo>
In số liệu ra màn hình và ghi work/4-pro-user/nhan_a_theo_nguoi.csv (chỉ số đếm).
File đọc log (có nguyên văn tin và câu AI trả lời) chỉ ghi vào thư mục ngoài repo truyền vào, không commit.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from c2_quynhanh import auto_mask, read_csv_dt, summarize_video_pairs  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
PRO = ROOT / "work" / "4-pro-user"
MUC = {"coc_loc": 0, "ngoai_bai": 0, "bam_nut": 1, "dap_ngan": 1, "tu_hoi": 2, "hoi_sau": 3, "neu_y_rieng": 4}
NHAN_A = list(MUC)
out_dir = Path(sys.argv[1])
assert ROOT not in out_dir.resolve().parents, "file đọc log có chữ người học, không ghi vào repo"

chon = pd.read_csv(PRO / "pro_user.csv").ma_hv.tolist()
C = read_csv_dt("05_tutor_chat.csv")
C = C[C.ma_hv.isin(chon)].sort_values("dt")
lab = pd.read_csv(PRO / "labels.csv", encoding="utf-8")
assert set(lab.ma_tin) == set(C.ma_tin), "labels.csv chưa khớp danh sách tin"
C = C.merge(lab, on="ma_tin", validate="1:1")
C["nut"] = auto_mask(C)
assert (C[C.nut].nhan_A == "bam_nut").all(), "chưa chạy ep_nut"
S, V = read_csv_dt("02_app_sessions.csv"), read_csv_dt("04_video_events.csv")
S, V = S[S.ma_hv.isin(chon)], V[V.ma_hv.isin(chon)]
N7 = read_csv_dt("07_notebook_entries.csv", "tao_luc_vn")
N7 = N7[N7.ma_hv.isin(chon)]
P = summarize_video_pairs(V, read_csv_dt("03_videos.csv").set_index("video").do_dai_giay.to_dict())

rows = []
for u in chon:
    c, s, v = C[C.ma_hv == u], S[S.ma_hv == u], V[V.ma_hv == u]
    acts = pd.concat([c.dt, s.dt, v.dt, N7[N7.ma_hv == u].dt])
    fl = v[(v.su_kien == "video_segments_flushed") & v.cac_doan_da_xem.notna()]
    gio = acts.dt.hour
    r = {"ma_hv": u, "tu_ngay": f"{acts.min():%d/%m}", "den_ngay": f"{acts.max():%d/%m}", "so_ngay": acts.dt.date.nunique(),
         "thu_hay_vao": ", ".join(acts.dt.day_name().value_counts().index[:2]),
         "gio_trung_vi": int(gio.median()), "pct_toi_19_24h": round((gio >= 19).mean() * 100),
         "so_phien": int((s.su_kien == "session_started").sum()),
         "video_mo": int(P[P.ma_hv == u].shape[0]), "video_xong": int((P[(P.ma_hv == u)].pct_merged >= 0.8).sum()),
         "pct_doan_an_tab": round(((fl.ly_do_ghi == "hidden") | (fl.so_lan_chuyen_tab.fillna(0) > 0)).mean() * 100),
         "tua_qua_cau_hoi": int(v.tua_qua_cau_hoi.fillna(0).sum()),
         "tin": len(c), "tin_nut": int(c.nut.sum()), "tin_tra_loi_ai": int((c.kieu == "reply").sum()),
         "ngay_hoc_hoi": ", ".join(str(int(x)) for x in sorted(c.ngay_hoc.dropna().unique())),
         "vi_tri_trung_vi_giay": c.vi_tri_trong_video_giay.median(),
         "dang_lam_bai": int(c.dang_lam_bai.notna().sum()),
         "y_so": int((N7.ma_hv == u).sum()), "nho_nhan_xet": int(N7[N7.ma_hv == u].so_lan_nho_nhan_xet.sum()),
         **{k: int((c.nhan_A == k).sum()) for k in NHAN_A}}
    r["pct_muc_3_4"] = round(c.nhan_A.isin(["hoi_sau", "neu_y_rieng"]).mean() * 100)
    rows.append(r)
T = pd.DataFrame(rows).set_index("ma_hv")
T[["tin"] + NHAN_A + ["pct_muc_3_4"]].to_csv(PRO / "nhan_a_theo_nguoi.csv", encoding="utf-8")
print(T.T.to_string())
print("\nNhãn A, cả 4 người:", C.nhan_A.value_counts().to_dict(),
      f"· mức 3–4: {C.nhan_A.isin(['hoi_sau', 'neu_y_rieng']).mean():.1%}")

# File đọc log: mọi tin theo thời gian, kèm nhãn model; và 5 câu trả lời của AI để người đọc tự chấm.
# 5 câu: tin tự viết hỏi Snoop, chọn đều theo thời gian (đầu, giữa, cuối).
lines = []
for u in chon:
    c = C[C.ma_hv == u]
    lines += [f"\n# {u}\n"]
    for r in c.itertuples():
        lines.append(f"- {r.ma_tin} · {r.dt:%d/%m %H:%M} · ngày học {r.ngay_hoc} · {r.kieu} → {r.agent_duoc_goi} · "
                     f"[{r.nhan_A}] {r.ly_do_ngan}\n  HV: {r.cau_hoc_vien_viet}\n"
                     + (f"  AI đang được trả lời: {r.loi_ai_dang_duoc_tra_loi}\n" if pd.notna(r.loi_ai_dang_duoc_tra_loi) else "")
                     + f"  AI: {r.cau_ai_tra_loi}")
(out_dir / "pro_user_log.md").write_text("\n".join(lines), encoding="utf-8")

cham = ["# Chấm 5 câu trả lời của AI cho mỗi pro user",
        "Mỗi câu: AI có trả lời đúng điều được hỏi không? Có rõ không? Có từ chối nhầm (bảo ngoài bài khi đó là nội dung bài) không?"]
for u in chon:
    q = C[(C.ma_hv == u) & ~C.nut & (C.kieu == "question") & (C.agent_tra_loi == "Trợ giảng Snoop")]
    if len(q) < 5:
        q = C[(C.ma_hv == u) & ~C.nut]
    pick = q.iloc[np.linspace(0, len(q) - 1, 5).round().astype(int)]
    cham.append(f"\n## {u}")
    for r in pick.itertuples():
        cham.append(f"\n### {r.ma_tin} · ngày học {r.ngay_hoc}\nHV: {r.cau_hoc_vien_viet}\n\nAI: {r.cau_ai_tra_loi}\n\n"
                    "Đúng điều được hỏi: … · Rõ: … · Từ chối nhầm: …")
(out_dir / "cham_5_cau_ai.md").write_text("\n".join(cham), encoding="utf-8")
print(f"\nĐã ghi {out_dir / 'pro_user_log.md'} và {out_dir / 'cham_5_cau_ai.md'} (ngoài repo, không commit)")
