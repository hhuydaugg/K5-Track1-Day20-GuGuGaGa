"""Chặng 2 (phần Quỳnh Anh): N3 xem hết video, N4 Sổ hiểu bài, kiểm tay 10 cặp,
đối chiếu AI (câu 1), dữ liệu & biểu đồ Dashboard phần B, và kiểm Giả thuyết 1.

Chạy từ thư mục gốc repo:  python -X utf8 work/scripts/c2_quynhanh.py
Đọc work/clean/hoc_vien.csv (2.036 tài khoản sạch, 588 người hoạt động trong 07/10–30/11).
Chỉ xuất bảng/số đã tổng hợp sang work/dashboard/ (không chứa ma_hv hay chữ người học).
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
CLEAN = ROOT / "work" / "clean" / "hoc_vien.csv"
DASH = ROOT / "work" / "dashboard"
DASH_DATA = DASH / "data_phan_b"

WIN_START = pd.Timestamp("2026-10-07")
WIN_END = pd.Timestamp("2026-12-01")
LAUNCH = pd.Timestamp("2026-11-17")


def read_csv_dt(name, time_col="thoi_diem_vn"):
    df = pd.read_csv(DATA / name, encoding="utf-8-sig")
    if time_col in df.columns:
        df["dt"] = pd.to_datetime(df[time_col])
    return df


def auto_mask(chat_df):
    t = chat_df["cau_hoc_vien_viet"].fillna("").str.strip()
    return (
        t.str.startswith("giải thích giúp mình đoạn này trong bài giảng")
        | t.str.startswith("Vì sao mình chọn sai câu này")
    )


def parse_intervals(series):
    iv = []
    for s in series.dropna():
        for part in str(s).split(";"):
            part = part.strip()
            if "-" in part:
                try:
                    a, b = map(float, part.split("-"))
                    if b > a:
                        iv.append((a, b))
                except ValueError:
                    pass
    return iv


def merge_intervals(iv, cap=None):
    if not iv:
        return []
    if cap is not None and pd.notna(cap):
        iv = [(max(0.0, a), min(float(cap), b)) for a, b in iv if min(float(cap), b) > max(0.0, a)]
        if not iv:
            return []
    iv.sort()
    merged = [iv[0]]
    for a, b in iv[1:]:
        if a <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    return merged


def summarize_video_pairs(vdf, v3_len):
    rows = []
    for (u, vid), g in vdf.groupby(["ma_hv", "video"], sort=True):
        dur = v3_len.get(vid, np.nan)
        iv = parse_intervals(g.loc[g["su_kien"] == "video_segments_flushed", "cac_doan_da_xem"])
        merged = merge_intervals(iv, cap=dur if pd.notna(dur) else None)
        ml = sum(b - a for a, b in merged)
        rl = sum(b - a for a, b in iv)
        has_ended = bool((g["su_kien"] == "video_ended").any())
        has_opened = bool((g["su_kien"] == "video_opened").any())
        pct_m = ml / dur if pd.notna(dur) and dur > 0 else np.nan
        pct_r = rl / dur if pd.notna(dur) and dur > 0 else np.nan
        max_pos = max((b for _, b in merged), default=0.0) / dur if pd.notna(dur) and dur > 0 else np.nan
        rows.append((u, vid, dur, ml, rl, pct_m, pct_r, max_pos, has_ended, has_opened, len(g)))
    return pd.DataFrame(
        rows,
        columns=[
            "ma_hv", "video", "dur", "merged_sec", "raw_sec",
            "pct_merged", "pct_raw", "max_pos", "has_ended", "has_opened", "n_events",
        ],
    )


def pct(a, b):
    return f"{a / b:.1%}" if b else "-"


def main():
    hv = pd.read_csv(CLEAN, encoding="utf-8-sig")
    real_ids = set(hv.loc[hv["ly_do_loc"].isna() | (hv["ly_do_loc"] == ""), "ma_hv"])
    active_ids = set(hv.loc[(hv["ly_do_loc"].isna() | (hv["ly_do_loc"] == "")) & hv["hoat_dong"], "ma_hv"])

    S = read_csv_dt("02_app_sessions.csv")
    V3 = pd.read_csv(DATA / "03_videos.csv", encoding="utf-8-sig")
    V4 = read_csv_dt("04_video_events.csv")
    C5 = read_csv_dt("05_tutor_chat.csv")
    N7 = read_csv_dt("07_notebook_entries.csv", time_col="tao_luc_vn")
    N8 = read_csv_dt("08_notebook_events.csv")

    v3_len = V3.set_index("video")["do_dai_giay"].to_dict()
    v4w = V4[(V4["ma_hv"].isin(active_ids)) & (V4["dt"] >= WIN_START) & (V4["dt"] < WIN_END)].copy()
    pv = summarize_video_pairs(v4w, v3_len)
    pv_valid = pv[pv["dur"].notna() & (pv["dur"] > 0)].sort_values(["ma_hv", "video"]).reset_index(drop=True)

    # 1. N3
    n_pairs = len(pv_valid)
    n_vid_users = pv["ma_hv"].nunique()
    done_80 = (pv_valid["pct_merged"] >= 0.80).sum()
    done_90 = (pv_valid["pct_merged"] >= 0.90).sum()
    ended_pair = pv_valid["has_ended"].sum()
    ended_lt80 = (pv_valid["has_ended"] & (pv_valid["pct_merged"] < 0.80)).sum()
    ge80_no_end = ((pv_valid["pct_merged"] >= 0.80) & (~pv_valid["has_ended"])).sum()
    raw_gt100 = (pv_valid["pct_raw"] > 1.0).sum()
    raw_ge80 = (pv_valid["pct_raw"] >= 0.80).sum()

    u_80 = pv_valid.loc[pv_valid["pct_merged"] >= 0.80, "ma_hv"].nunique()
    u_90 = pv_valid.loc[pv_valid["pct_merged"] >= 0.90, "ma_hv"].nunique()
    u_end = pv.loc[pv["has_ended"], "ma_hv"].nunique()
    n_opened_ev = (v4w["su_kien"] == "video_opened").sum()
    n_ended_ev = (v4w["su_kien"] == "video_ended").sum()

    print("=== N3 · XEM HẾT VIDEO (trên tập sạch N1+N2: 588 người hoạt động) ===")
    print(f"Tổng cặp có độ dài hợp lệ: {n_pairs} (trên {len(pv)} cặp mở/xem, {n_vid_users} người có log video)")
    print(f"[CHỌN] Gộp đoạn duy nhất >=80%: {done_80}/{n_pairs} cặp ({pct(done_80, n_pairs)}) | {u_80}/588 người ({pct(u_80, len(active_ids))}) | {u_80}/{n_vid_users} người mở video ({pct(u_80, n_vid_users)})")
    print(f"Tham khảo >=90%: {done_90}/{n_pairs} cặp ({pct(done_90, n_pairs)}) | {u_90}/588 người ({pct(u_90, len(active_ids))})")
    print(f"[BỎ 1] Chỉ dựa vào video_ended (cặp): {ended_pair}/{n_pairs} cặp ({pct(ended_pair, n_pairs)}) | {u_end}/588 người ({pct(u_end, len(active_ids))})")
    print(f"[BỎ 2] Đếm theo lượt mở video (video_ended / video_opened): {n_ended_ev}/{n_opened_ev} ({pct(n_ended_ev, n_opened_ev)})")
    print(f"Lệch giữa 2 luật: {ended_lt80} cặp có video_ended nhưng gộp <80% | {ge80_no_end} cặp >=80% nhưng không có video_ended")
    print(f"Nếu không gộp đoạn trùng: {raw_gt100} cặp >100% | >=80%: {raw_ge80}/{n_pairs} ({pct(raw_ge80, n_pairs)})")

    # 2. N4
    actions = pd.concat([df[["ma_hv", "dt"]] for df in (S, V4, C5, N7, N8)])
    act_launch = real_ids & set(actions[(actions["dt"] >= LAUNCH) & (actions["dt"] < WIN_END)]["ma_hv"])
    n8_r = N8[(N8["ma_hv"].isin(real_ids)) & (N8["dt"] >= LAUNCH) & (N8["dt"] < WIN_END)].copy()
    n7_r = N7[(N7["ma_hv"].isin(real_ids)) & (N7["dt"] >= LAUNCH) & (N7["dt"] < WIN_END)].copy()
    u_open = set(n8_r.loc[n8_r["su_kien"] == "so_hieu_bai_opened", "ma_hv"])
    u_wrote = set(n7_r["ma_hv"])
    u_rev = set(n7_r.loc[n7_r["so_lan_nho_nhan_xet"] >= 2, "ma_hv"])

    print("\n=== N4 · SỔ HIỂU BÀI (từ ngày ra mắt 17/11/2026) ===")
    print(f"Người hoạt động thật từ 17/11: {len(act_launch)}")
    print(f"[CHỌN] Viết >=1 ý (07) / người hoạt động từ 17/11: {len(u_wrote)}/{len(act_launch)} = {pct(len(u_wrote), len(act_launch))}")
    print(f"[BỎ 1] Mở tab sổ (08) / người hoạt động từ 17/11: {len(u_open)}/{len(act_launch)} = {pct(len(u_open), len(act_launch))}")
    print(f"[BỎ 2] Viết >=1 ý / toàn bộ người hoạt động (588): {len(u_wrote)}/{len(active_ids)} = {pct(len(u_wrote), len(active_ids))}")
    print(f"[BỎ 3] Viết >=1 ý / toàn bộ tài khoản sạch (2.036): {len(u_wrote)}/{len(real_ids)} = {pct(len(u_wrote), len(real_ids))}")
    print(f"Chuyển đổi mở -> viết: {len(u_wrote)}/{len(u_open)} ({pct(len(u_wrote), len(u_open))}) | viết -> nhờ sửa >=2 lần: {len(u_rev)}/{len(u_wrote)} ({pct(len(u_rev), len(u_wrote))})")

    # 3. Kiểm tay 10 cặp
    print("\n=== KIỂM TAY 10 CẶP NGƯỜI x VIDEO (seed=20) ===")
    sample10 = pv_valid.sample(10, random_state=20).reset_index(drop=True)
    for idx, r in sample10.iterrows():
        g = v4w[(v4w["ma_hv"] == r["ma_hv"]) & (v4w["video"] == r["video"])].sort_values("dt")
        span = (g["dt"].max() - g["dt"].min()).total_seconds()
        n_seek = int((g["su_kien"] == "video_seeked").sum())
        n_hid = int((g["ly_do_ghi"] == "hidden").sum())
        print(f"  {idx+1:2d}. {r['ma_hv']} x {r['video']} | dur={r['dur']:.0f}s | gộp={r['merged_sec']:.1f}s ({r['pct_merged']*100:.1f}%) | ended={r['has_ended']} | seek={n_seek} | hidden={n_hid} | wall={span:.0f}s | ev={r['n_events']}")

    # 4. Đối chiếu AI - Câu 1
    ai_denom_0 = set(S["ma_hv"]) | set(V4["ma_hv"]) | set(C5["ma_hv"])
    pv_all = summarize_video_pairs(V4, v3_len)
    c0 = pv_all.loc[pv_all["has_ended"] | (pv_all["pct_merged"] >= 0.90), "ma_hv"].nunique()
    pv_n1 = pv_all[pv_all["ma_hv"].isin(real_ids)]
    d1 = len(ai_denom_0 & real_ids)
    c1 = pv_n1.loc[pv_n1["has_ended"] | (pv_n1["pct_merged"] >= 0.90), "ma_hv"].nunique()
    c2 = pv_valid.loc[pv_valid["has_ended"] | (pv_valid["pct_merged"] >= 0.90), "ma_hv"].nunique()

    print("\n=== ĐỐI CHIẾU AI · CÂU 1 ===")
    print(f"0. Cách của AI (ended OR >=90%, không lọc, mọi thời gian / 02|04|05): {c0}/{len(ai_denom_0)} = {pct(c0, len(ai_denom_0))}")
    print(f"1. + Lọc tài khoản (N1): {c1}/{d1} = {pct(c1, d1)}")
    print(f"2. + Chỉ tính 07/10-30/11 và người hoạt động N2: {c2}/{len(active_ids)} = {pct(c2, len(active_ids))}")
    print(f"3. + Luật N3 (gộp đoạn >=80%, bỏ video_ended giả) [CHỌN]: {u_80}/{len(active_ids)} = {pct(u_80, len(active_ids))}")

    # 5. Kiểm Giả thuyết 1
    c5w = C5[(C5["ma_hv"].isin(active_ids)) & (C5["dt"] >= WIN_START) & (C5["dt"] < WIN_END)].copy()
    c5w["is_auto"] = auto_mask(c5w)
    ai_self_users = set(c5w.loc[~c5w["is_auto"], "ma_hv"])
    days_map = actions[(actions["ma_hv"].isin(active_ids)) & (actions["dt"] >= WIN_START) & (actions["dt"] < WIN_END)].assign(d=lambda x: x["dt"].dt.normalize()).groupby("ma_hv")["d"].nunique()
    u_vid = pv_valid.groupby("ma_hv").agg(vids_done=("pct_merged", lambda s: int((s >= 0.80).sum()))).reset_index()
    u_vid["has_ai_self"] = u_vid["ma_hv"].isin(ai_self_users)
    u_vid["days"] = u_vid["ma_hv"].map(days_map).fillna(0)
    print("\n=== KIỂM GIẢ THUYẾT 1 (trong 583 người có log video) ===")
    for flag, grp in u_vid.groupby("has_ai_self"):
        lbl = "Có tự viết chat AI" if flag else "Không tự viết chat AI"
        print(f"  {lbl:22s}: n={len(grp):3d} | >=1 video >=80%: {(grp['vids_done']>=1).mean()*100:5.1f}% | TB video xong={grp['vids_done'].mean():.2f} | quay lại >=2 ngày={(grp['days']>=2).mean()*100:5.1f}% (trung vị {grp['days'].median():.0f} ngày)")

    # 6. Xuất dữ liệu tổng hợp & biểu đồ Phần B
    DASH.mkdir(parents=True, exist_ok=True)
    DASH_DATA.mkdir(parents=True, exist_ok=True)

    milestones = list(range(0, 101, 10))
    drop_rows = []
    for p in milestones:
        cnt = int((pv_valid["pct_merged"] >= p / 100.0).sum())
        drop_rows.append({"moc_pct": p, "so_cap_phu_dat_moc": cnt, "ty_le_pct": round(cnt / n_pairs * 100, 1)})
    df_drop = pd.DataFrame(drop_rows)
    df_drop.to_csv(DASH_DATA / "video_dropoff.csv", index=False, encoding="utf-8")

    c5_pos = c5w[c5w["vi_tri_trong_video_giay"].notna() & c5w["ngay_hoc"].notna()][["ngay_hoc", "vi_tri_trong_video_giay", "is_auto"]].copy()
    c5_pos["loai"] = np.where(c5_pos["is_auto"], "bam_nut", "tu_viet")
    c5_pos = c5_pos.rename(columns={"vi_tri_trong_video_giay": "vi_tri_giay"})[["ngay_hoc", "vi_tri_giay", "loai"]]
    c5_pos.to_csv(DASH_DATA / "ai_chat_positions.csv", index=False, encoding="utf-8")

    n8_r["ngay"] = n8_r["dt"].dt.strftime("%Y-%m-%d")
    n7_r["ngay"] = n7_r["dt"].dt.strftime("%Y-%m-%d")
    all_days = pd.date_range("2026-11-17", "2026-11-30").strftime("%Y-%m-%d")
    nb_rows = []
    for d in all_days:
        op = int(n8_r.loc[(n8_r["ngay"] == d) & (n8_r["su_kien"] == "so_hieu_bai_opened"), "ma_hv"].nunique())
        wr = int(n7_r.loc[n7_r["ngay"] == d, "ma_hv"].nunique())
        rv = int(n8_r.loc[(n8_r["ngay"] == d) & (n8_r["su_kien"] == "so_hieu_bai_reviewed") & (n8_r["lan_nho_nhan_xet"] >= 2), "ma_hv"].nunique())
        nb_rows.append({"ngay": d, "so_nguoi_mo": op, "so_nguoi_viet": wr, "so_nguoi_sua_tu_2_lan": rv})
    df_nb = pd.DataFrame(nb_rows)
    df_nb.to_csv(DASH_DATA / "notebook_daily.csv", index=False, encoding="utf-8")

    plt.rcParams["axes.edgecolor"] = "#CBD5E1"
    plt.rcParams["axes.linewidth"] = 0.8

    def draw_b1(ax):
        ax.plot(df_drop["moc_pct"], df_drop["ty_le_pct"], marker="o", color="#2563EB", linewidth=2.4)
        ax.fill_between(df_drop["moc_pct"], df_drop["ty_le_pct"], color="#DBEAFE", alpha=0.55)
        ax.axvline(80, color="#DC2626", linestyle="--", linewidth=1.2, label="Ngưỡng xem hết (80%)")
        ax.annotate("Tụt mạnh 46,8 điểm %\nở 10% đầu (53,2%)", xy=(10, 53.2), xytext=(22, 74),
                    arrowprops=dict(arrowstyle="->", color="#1E293B"), fontsize=9, fontweight="bold", color="#1E293B")
        ax.annotate("42,5% đạt >=80%\n(2.095 / 4.930 cặp)", xy=(80, 42.5), xytext=(52, 20),
                    arrowprops=dict(arrowstyle="->", color="#DC2626"), fontsize=9, fontweight="bold", color="#B91C1C")
        ax.set_title("B1 · Video bỏ dở ở đâu (4.930 cặp người × video)", fontsize=11, fontweight="bold", pad=10)
        ax.set_xlabel("% độ dài video đã phát thực chất (đã gộp đoạn trùng)")
        ax.set_ylabel("% cặp đạt từ mốc trở lên")
        ax.set_xlim(0, 102)
        ax.set_ylim(0, 108)
        ax.grid(True, linestyle=":", alpha=0.5)
        ax.legend(loc="upper right", fontsize=8)

    def draw_b2(ax):
        sw = c5_pos[c5_pos["loai"] == "tu_viet"]
        bt = c5_pos[c5_pos["loai"] == "bam_nut"]
        ax.scatter(sw["vi_tri_giay"], sw["ngay_hoc"], s=14, alpha=0.55, color="#0D9488", label=f"Tự viết ({len(sw)})")
        ax.scatter(bt["vi_tri_giay"], bt["ngay_hoc"], s=14, alpha=0.45, color="#F59E0B", label=f"Bấm nút ({len(bt)})")
        ax.set_title(f"B2 · Trợ giảng AI được hỏi ở đâu ({len(c5_pos)} tin có mốc giây)", fontsize=11, fontweight="bold", pad=10)
        ax.set_xlabel("Vị trí trong video (giây)")
        ax.set_ylabel("Ngày học trong khoá")
        ax.set_xlim(-15, min(900, c5_pos["vi_tri_giay"].quantile(0.99) + 30))
        ax.grid(True, linestyle=":", alpha=0.5)
        ax.legend(loc="upper right", fontsize=8)

    def draw_b3(ax):
        x = np.arange(len(df_nb))
        w = 0.28
        ax.bar(x - w, df_nb["so_nguoi_mo"], width=w, color="#94A3B8", label="Mở tab sổ")
        ax.bar(x, df_nb["so_nguoi_viet"], width=w, color="#2563EB", label="Viết ý chính")
        ax.bar(x + w, df_nb["so_nguoi_sua_tu_2_lan"], width=w, color="#16A34A", label="Sửa lại (>=2 lần)")
        ax.set_xticks(x)
        ax.set_xticklabels([d[5:] for d in df_nb["ngay"]], rotation=45, ha="right", fontsize=8)
        ax.annotate("Đỉnh 27/11:\n45 mở · 9 viết · 7 sửa", xy=(10, 45), xytext=(4.8, 36),
                    arrowprops=dict(arrowstyle="->", color="#1E293B"), fontsize=8.5, fontweight="bold")
        ax.set_title("B3 · Sổ hiểu bài sau ra mắt (17/11–30/11)", fontsize=11, fontweight="bold", pad=10)
        ax.set_ylabel("Số người học thật (mỗi ngày)")
        ax.grid(True, axis="y", linestyle=":", alpha=0.5)
        ax.legend(loc="upper left", fontsize=8)

    for fn, drawer in [
        ("phan_b_1_video_dropoff.png", draw_b1),
        ("phan_b_2_ai_positions.png", draw_b2),
        ("phan_b_3_so_hieu_bai.png", draw_b3),
    ]:
        fig, ax = plt.subplots(figsize=(7.5, 4.4), dpi=150)
        drawer(ax)
        fig.tight_layout()
        fig.savefig(DASH / fn, dpi=150)
        plt.close(fig)

    fig, axes = plt.subplots(1, 3, figsize=(18, 4.8), dpi=150)
    draw_b1(axes[0])
    draw_b2(axes[1])
    draw_b3(axes[2])
    fig.suptitle("Dashboard Phần B · Hành vi theo ba tính năng (tập sạch N1+N2: 588 người hoạt động, 07/10–30/11)", fontsize=13, fontweight="bold", y=1.02)
    fig.tight_layout()
    fig.savefig(DASH / "phan_b_tong_hop.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"\nĐã xuất CSV tổng hợp & 4 ảnh biểu đồ Phần B vào {DASH}")


if __name__ == "__main__":
    main()
