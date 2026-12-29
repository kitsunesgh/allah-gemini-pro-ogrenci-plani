# -*- coding: utf-8 -*-
"""
Akademik Grafik Üretici (assets/grafikler.py)
Konu: Allah'ın Gemini Pro (Google AI Pro/Plus) Öğrenci Planını Satın Almamız Hakkında Bir Emri Var mı?
Not: Tüm sayısal veriler research/kaynaklar.md dosyasındaki doğrulanmış kaynaklardan alınmıştır.
Temsili/illüstratif grafikler açıkça işaretlenmiştir.
"""

import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Arc

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

# Genel akademik stil ayarları (Türkçe karakter destekli DejaVu Sans)
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 13,
    "axes.titleweight": "bold",
    "axes.labelsize": 10.5,
    "axes.edgecolor": "#CBD5E1",
    "axes.linewidth": 0.9,
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FAFBFD",
    "grid.color": "#E2E8F0",
    "grid.linestyle": "--",
    "grid.linewidth": 0.7,
    "savefig.dpi": 150,
})

NAVY = "#1B365D"
TEAL = "#2A9D8F"
BLUE = "#3B82F6"
AMBER = "#D97706"
CORAL = "#DC2626"
SLATE = "#475569"
LIGHT_GRAY = "#F1F5F9"


def add_footer(fig, text):
    fig.text(
        0.5, 0.01, text,
        ha="center", va="bottom",
        fontsize=8.2, color="#64748B", style="italic"
    )


# -------------------------------------------------------------------------
# 1) assets/maliyet_orani.png
# -------------------------------------------------------------------------
def chart_maliyet_orani():
    plans = [
        "Google AI Plus\n(Öğrenci 1. Yıl)\n0 TL/ay",
        "Google AI Plus\n(Standart)\n199,99 TL/ay",
        "Google AI Pro\n(Standart)\n869,99 TL/ay",
        "Google AI Ultra\n(5x Standart)\n4.749,99 TL/ay",
    ]
    kyk_pct = [0.0, 5.00, 21.75, 118.75]
    asgari_pct = [0.0, 0.71, 3.10, 16.92]

    x = np.arange(len(plans))
    w = 0.36

    fig, ax = plt.subplots(figsize=(9.5, 5.4))
    b1 = ax.bar(x - w/2, kyk_pct, w, label="Lisans KYK Bursu Payı (4.000 TL/ay)", color=NAVY, zorder=3)
    b2 = ax.bar(x + w/2, asgari_pct, w, label="Net Asgari Ücret Payı (28.075,50 TL/ay)", color=TEAL, zorder=3)

    ax.axhline(100, color=CORAL, linestyle=":", linewidth=1.3, zorder=2)
    ax.text(0.05, 102.5, "%100 = Aylık Lisans KYK Bursunun Tamamı", color=CORAL, fontsize=8.5, fontweight="bold")

    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            ax.annotate(
                f"%{h:.2f}".replace(".", ","),
                xy=(bar.get_x() + bar.get_width() / 2, h),
                xytext=(0, 4),
                textcoords="offset points",
                ha="center", va="bottom", fontsize=8.8, fontweight="bold", color="#1E293B"
            )

    ax.set_ylabel("Aylık Gelir / Burs İçindeki Pay (%)")
    ax.set_title("Türkiye'de Google AI Planlarının 2026 KYK Bursu ve Asgari Ücret İçindeki Payı", pad=14, color=NAVY)
    ax.set_xticks(x)
    ax.set_xticklabels(plans, fontsize=9.2)
    ax.set_ylim(0, 134)
    ax.yaxis.grid(True, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=True, facecolor="white", edgecolor="#CBD5E1", loc="upper left")

    fig.subplots_adjust(bottom=0.19, top=0.89)
    add_footer(fig, "Kaynak: Google AI TR (Aralık 2026), Vergide Gündem (2026 Net Asgari Ücret), Parafomo (2026 KYK Bursu). Paylar hesaplanmış türetilmiş veridir.")
    fig.savefig(os.path.join(OUT_DIR, "maliyet_orani.png"), bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


# -------------------------------------------------------------------------
# 2) assets/ogrenci_ai_kullanimi.png
# -------------------------------------------------------------------------
def chart_ogrenci_ai_kullanimi():
    labels = [
        "Birleşik Krallık Lisans (HEPI 2026)",
        "Birleşik Krallık Lisans (HEPI 2025)",
        "Küresel 16 Ülke Öğrenci (DEC 2024)",
        "Birleşik Krallık Lisans (HEPI 2024)",
        "Türkiye 16–24 Yaş Üretken YZ (TÜİK 2025)",
        "ABD 13–17 Yaş Ödev/ChatGPT (Pew 2024)",
        "Türkiye Genel Nüfus Üretken YZ (TÜİK 2025)",
    ]
    values = [95.0, 92.0, 86.0, 66.0, 38.5, 26.0, 17.2]
    colors = [NAVY, NAVY, BLUE, "#60A5FA", TEAL, AMBER, "#94A3B8"]

    y = np.arange(len(labels))
    fig, ax = plt.subplots(figsize=(9.6, 5.2))
    bars = ax.barh(y, values, color=colors, height=0.62, zorder=3)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.3)
    ax.invert_yaxis()

    for bar, val in zip(bars, values):
        txt = f"%{val:.1f}".replace(".", ",") if val % 1 != 0 else f"%{int(val)}"
        ax.text(val + 1.4, bar.get_y() + bar.get_height()/2, txt,
                va="center", ha="left", fontsize=9.5, fontweight="bold", color="#1E293B")

    ax.set_xlabel("Kullanım Oranı (%)")
    ax.set_title("Öğrenci ve Gençlerde Yapay Zekâ Kullanım Oranları (Uluslararası ve Türkiye)", pad=14, color=NAVY)
    ax.set_xlim(0, 108)
    ax.xaxis.grid(True, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.subplots_adjust(bottom=0.16, top=0.89)
    add_footer(fig, "Kaynak: HEPI/Kortext (2024–2026), Digital Education Council (2024), TÜİK/OECD (2025), Pew Research Center (Ocak 2025).")
    fig.savefig(os.path.join(OUT_DIR, "ogrenci_ai_kullanimi.png"), bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


# -------------------------------------------------------------------------
# 3) assets/fayda_risk.png
# -------------------------------------------------------------------------
def chart_fayda_risk():
    categories = [
        "Pratikte Performans:\nGPT Tutor (İpucu Odaklı)",
        "Pratikte Performans:\nGPT Base (Doğrudan Yanıt)",
        "Desteksiz Sınav:\nGPT Tutor (Korunan Öğrenme)",
        "Desteksiz Sınav:\nGPT Base ('Koltuk Değneği' Kaybı)",
    ]
    values = [127, 48, 0, -17]
    colors = [TEAL, BLUE, SLATE, CORAL]

    y = np.arange(len(categories))
    fig, ax = plt.subplots(figsize=(9.6, 5.2))
    bars = ax.barh(y, values, color=colors, height=0.55, zorder=3)
    ax.set_yticks(y)
    ax.set_yticklabels(categories, fontsize=9.3)
    ax.invert_yaxis()
    ax.axvline(0, color="#1E293B", linewidth=1.2, zorder=4)

    for bar, val in zip(bars, values):
        if val > 0:
            ax.text(val + 3, bar.get_y() + bar.get_height()/2, f"+%{val}",
                    va="center", ha="left", fontsize=10, fontweight="bold", color=TEAL if val > 100 else BLUE)
        elif val < 0:
            ax.text(val - 3, bar.get_y() + bar.get_height()/2, f"%{val}",
                    va="center", ha="right", fontsize=10, fontweight="bold", color=CORAL)
        else:
            ax.text(3, bar.get_y() + bar.get_height()/2, "~%0 (Kontrol grubuyla başa baş)",
                    va="center", ha="left", fontsize=9.2, fontweight="bold", color=SLATE)

    ax.set_xlabel("Kontrol Grubuna Göre Performans Farkı (%)")
    ax.set_title("Yapay Zekânın Öğrenmeye Etkisi: Pratikte Kazanç vs. Desteksiz Sınavda Risk", pad=14, color=NAVY)
    ax.set_xlim(-42, 152)
    ax.xaxis.grid(True, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Ek nitel bulgular kutusu (MIT & MSFT/CMU)
    note_text = (
        "Destekleyici Nitel Bulgular:\n"
        "• MIT Media Lab (EEG, 2025): LLM kullanımı en düşük beyin bağlantısallığı ('bilişsel borç').\n"
        "• Microsoft & CMU (CHI 2025): YZ'ye güven arttıkça eleştirel düşünme çabası azalıyor."
    )
    ax.text(
        0.98, 0.06, note_text,
        transform=ax.transAxes, ha="right", va="bottom",
        fontsize=8.3, color="#1E293B",
        bbox=dict(boxstyle="round,pad=0.5", facecolor="#FEF3C7", edgecolor="#F59E0B", linewidth=0.9)
    )

    fig.subplots_adjust(bottom=0.17, top=0.89)
    add_footer(fig, "Kaynak: Bastani vd., Wharton/UPenn (PNAS 2025); MIT Media Lab (2025); Microsoft Research & CMU (ACM CHI 2025).")
    fig.savefig(os.path.join(OUT_DIR, "fayda_risk.png"), bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


# -------------------------------------------------------------------------
# 4) assets/fibonacci.png  (TEMSİLİ / İLLÜSTRATİF)
# -------------------------------------------------------------------------
def chart_fibonacci():
    fib = [1, 1, 2, 3, 5, 8, 13, 21]
    labels = [
        "1 — Niyet (Buhârî)",
        "1 — Gerçek İhtiyaç",
        "2 — Bütçe & İsraf Sınırı",
        "3 — Ücretsiz Alternatifler",
        "5 — Fıkhî Hüküm (Mübah)",
        "8 — Pedagojik Risk (Bilişsel Borç)",
        "13 — Etik, Mahremiyet & Dürüstlük",
        "21 — Dengeli Karar Sentezi",
    ]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 5.2), gridspec_kw={"width_ratios": [1.0, 1.35]})

    # Sol panel: Fibonacci Spiral (6 kare: 1,1,2,3,5,8)
    squares = [
        (0, 0, 1, 180, 270, 1, 1),
        (1, 0, 1, 270, 360, 1, 1),
        (0, 1, 2, 0, 90, 0, 1),
        (-3, 0, 3, 90, 180, 0, 0),
        (-3, -5, 5, 180, 270, 2, 0),
        (2, -5, 8, 270, 360, 2, 3),
    ]
    # Basit ve temiz spiral çizimi (parametrik logaritmik spiral + Fibonacci kareleri)
    palette = ["#DBEAFE", "#BFDBFE", "#93C5FD", "#60A5FA", "#3B82F6", "#1D4ED8"]
    # Kareler (x, y, size) ve çeyrek daire merkezi (cx, cy, t1, t2)
    sq_defs = [
        (0, 0, 1, 1, 0, 90, 180),
        (0, -1, 1, 1, 0, 180, 270),
        (1, -1, 2, 1, 1, 270, 360),
        (0, 1, 3, 0, 1, 0, 90),
        (-5, -1, 5, 0, -1, 90, 180),
        (-5, -9, 8, 3, -1, 180, 270),
    ]
    for (x, y, s, cx, cy, t1, t2), col in zip(sq_defs, palette):
        rect = plt.Rectangle((x, y), s, s, facecolor=col, edgecolor=NAVY, linewidth=1.1, alpha=0.55)
        ax1.add_patch(rect)
        arc = Arc((cx, cy), 2*s, 2*s, angle=0, theta1=t1, theta2=t2, color=CORAL, linewidth=2.2)
        ax1.add_patch(arc)
        ax1.text(x + s/2, y + s/2, str(s), ha="center", va="center",
                 fontsize=9 if s < 3 else 11, fontweight="bold", color=NAVY)

    ax1.set_xlim(-5.5, 3.6)
    ax1.set_ylim(-9.5, 4.5)
    ax1.set_aspect("equal")
    ax1.axis("off")
    ax1.set_title("Fibonacci Spiral Yapısı (1–8)\n[TEMSİLİ / İLLÜSTRATİF]", fontsize=11, color=NAVY)

    # Sağ panel: Argüman Merdiveni (1, 1, 2, 3, 5, 8, 13, 21)
    y_pos = np.arange(len(fib))
    bar_colors = plt.cm.Blues(np.linspace(0.35, 0.9, len(fib)))
    ax2.barh(y_pos, fib, color=bar_colors, height=0.62, edgecolor=NAVY, linewidth=0.7, zorder=3)
    ax2.invert_yaxis()
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(labels, fontsize=9)
    for i, v in enumerate(fib):
        ax2.text(v + 0.5, i, f"F({i+1}) = {v}", va="center", ha="left", fontsize=8.8, fontweight="bold", color=NAVY)

    ax2.set_xlim(0, 27)
    ax2.set_xlabel("Temsili Ağırlık / Katman Genişliği (Fibonacci Dizisi)")
    ax2.set_title("Fibonacci Ağırlıklı Karar Merdiveni [TEMSİLİ]", fontsize=11, color=NAVY)
    ax2.xaxis.grid(True, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.suptitle("Temsili Analoji: Fibonacci Dizisi ile Katmanlı Değerlendirme Çerçevesi", fontsize=13, fontweight="bold", color=NAVY, y=0.98)
    fig.subplots_adjust(bottom=0.16, top=0.84, wspace=0.35)
    add_footer(fig, "UYARI: Bu grafik tamamen TEMSİLİ / İLLÜSTRATİF bir kavramsal modeldir; ampirik ölçüm veya fıkhî ağırlıklandırma iddiası taşımaz.")
    fig.savefig(os.path.join(OUT_DIR, "fibonacci.png"), bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


# -------------------------------------------------------------------------
# 5) assets/kronoloji.png
# -------------------------------------------------------------------------
def chart_kronoloji():
    events = [
        ("610–632", "Kur'an'ın Nüzulü\n(İlim, israf, helal ticaret\nilkeleri; özel yazılım emri yok)"),
        ("8.–11. yy", "Klasik Fıkıh Usulü\n(İbâha-i asliyye, maslahat,\nsedd-i zerâî kaideleri)"),
        ("1990'lar", "İnternet & Dijital Çağ\n(Bilgiye erişim ve çevrimiçi\nabonelik ekonomisi)"),
        ("Kasım 2022", "ChatGPT'nin Çıkışı\n(Üretken YZ'nin eğitime\nkitlesel girişi)"),
        ("2023–2024", "Google Gemini Dönemi\n(Gemini modelleri ve\nGraphCast/GenCast)"),
        ("Mayıs 2025", "IIFA Karar 258 & Fetvalar\n(YZ aslen mübah; müstakil\nfetva mercii olamaz)"),
        ("2025–2026", "Öğrenci Kampanyaları\n(ABD: AI Pro, TR: AI Plus\n1 yıl ücretsiz; 31 Ara 2026)"),
    ]

    fig, ax = plt.subplots(figsize=(11.5, 4.8))
    xs = np.linspace(0.5, 9.5, len(events))
    ax.plot([0.2, 9.8], [0, 0], color=NAVY, linewidth=2.5, zorder=2)

    for i, (year, desc) in enumerate(events):
        x = xs[i]
        above = (i % 2 == 0)
        y_end = 1.05 if above else -1.05
        col = TEAL if i >= 5 else NAVY
        ax.scatter(x, 0, s=110, color=col, edgecolor="white", linewidth=1.8, zorder=4)
        ax.plot([x, x], [0, y_end * 0.72], color=col, linewidth=1.4, linestyle="-", zorder=2)

        va = "bottom" if above else "top"
        y_box = y_end * 0.78
        ax.text(
            x, y_box, f"{year}\n{desc}",
            ha="center", va=va, fontsize=8.3, color="#1E293B",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#F8FAFC" if i < 5 else "#ECFDF5",
                      edgecolor=col, linewidth=1.0)
        )

    ax.set_xlim(0, 10.35)
    ax.set_ylim(-2.35, 2.35)
    ax.axis("off")
    ax.set_title("Kronolojik Perspektif: Vahiyden Klasik Fıkha ve 2026 Yapay Zekâ Öğrenci Planlarına", pad=10, color=NAVY, fontsize=12.5)

    fig.subplots_adjust(bottom=0.12, top=0.88)
    add_footer(fig, "Kaynak: Kur'an-ı Kerim, Klasik Fıkıh Literatürü, IIFA Karar 258 (Mayıs 2025), Dar al-Ifta Fetva 22255 (2025), Google AI (2025–2026).")
    fig.savefig(os.path.join(OUT_DIR, "kronoloji.png"), bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


# -------------------------------------------------------------------------
# 6) assets/enerji_su.png
# -------------------------------------------------------------------------
def chart_enerji_su():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.8))

    # Sol panel: IEA Küresel Veri Merkezi Elektrik Tüketimi (TWh)
    years = ["2024\n(Gerçekleşen)", "2030\n(Baz Senaryo)"]
    twh = [415, 945]
    bars1 = ax1.bar(years, twh, color=[NAVY, CORAL], width=0.48, zorder=3)
    for b, v in zip(bars1, twh):
        ax1.text(b.get_x() + b.get_width()/2, v + 22, f"~{v} TWh",
                 ha="center", va="bottom", fontsize=10.5, fontweight="bold", color="#1E293B")
    ax1.set_ylim(0, 1120)
    ax1.set_ylabel("Elektrik Tüketimi (TWh / yıl)")
    ax1.set_title("Küresel Veri Merkezi Elektrik Talebi\n(IEA Energy and AI, 2025)", fontsize=11, color=NAVY)
    ax1.yaxis.grid(True, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.annotate("2,28x artış\n(~%15/yıl)", xy=(1, 945), xytext=(0.35, 820),
                 arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.5),
                 fontsize=9, fontweight="bold", color=CORAL)

    # Sağ panel: Medyan 1 Gemini Metin Sorgusu Çevresel Ayak İzi (Google, Ağustos 2025)
    metrics = ["Elektrik\n(Wh)", "Su Tüketimi\n(mL)", "Karbon Emisyonu\n(gCO₂e)"]
    vals = [0.24, 0.26, 0.03]
    cols = [AMBER, BLUE, TEAL]
    bars2 = ax2.bar(metrics, vals, color=cols, width=0.5, zorder=3)
    labels_txt = ["0,24 Wh", "0,26 mL\n(~5 damla)", "0,03 gCO₂e"]
    for b, v, txt in zip(bars2, vals, labels_txt):
        ax2.text(b.get_x() + b.get_width()/2, v + 0.012, txt,
                 ha="center", va="bottom", fontsize=9.5, fontweight="bold", color="#1E293B")
    ax2.set_ylim(0, 0.36)
    ax2.set_ylabel("Medyan Sorgu Başına Değer (kendi biriminde)")
    ax2.set_title("Medyan 1 Gemini Metin Sorgusu Ayak İzi\n(Google Teknik Raporu, Ağustos 2025)", fontsize=11, color=NAVY)
    ax2.yaxis.grid(True, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.suptitle("Yapay Zekânın Ekolojik Boyutu: Makro Veri Merkezi Talebi ve Mikro Sorgu Ayak İzi", fontsize=12.5, fontweight="bold", color=NAVY, y=0.98)
    fig.subplots_adjust(bottom=0.17, top=0.83, wspace=0.28)
    add_footer(fig, "Kaynak: IEA 'Energy and AI' (2025); Google Teknik Raporu (Elsworth, Dean, Vahdat vd., Ağustos 2025, arXiv:2508.15734).")
    fig.savefig(os.path.join(OUT_DIR, "enerji_su.png"), bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


# -------------------------------------------------------------------------
# 7) assets/karar_agaci.png
# -------------------------------------------------------------------------
def chart_karar_agaci():
    fig, ax = plt.subplots(figsize=(10.5, 6.2))
    ax.set_xlim(0, 10.35)
    ax.set_ylim(0, 7.2)
    ax.axis("off")

    def draw_box(x, y, w, h, text, fc, ec, tc="#1E293B", bold=False, fs=9):
        box = FancyBboxPatch(
            (x - w/2, y - h/2), w, h,
            boxstyle="round,pad=0.12,rounding_size=0.15",
            facecolor=fc, edgecolor=ec, linewidth=1.4, zorder=3
        )
        ax.add_patch(box)
        ax.text(x, y, text, ha="center", va="center", fontsize=fs,
                fontweight="bold" if bold else "normal", color=tc, zorder=4)

    def draw_arrow(x1, y1, x2, y2, label="", lx=None, ly=None, col="#475569"):
        ax.annotate(
            "", xy=(x2, y2), xytext=(x1, y1),
            arrowprops=dict(arrowstyle="-|>", color=col, lw=1.4), zorder=2
        )
        if label:
            tx = (x1 + x2)/2 if lx is None else lx
            ty = (y1 + y2)/2 if ly is None else ly
            ax.text(tx, ty, label, ha="center", va="center", fontsize=8.3,
                    fontweight="bold", color=col,
                    bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none"))

    # Düğümler
    draw_box(5.0, 6.5, 4.4, 0.72, "BAŞLANGIÇ: Akademik / Öğrenme İhtiyacı Var mı?\n(Temel Hüküm: Mübah / Serbest)", "#EFF6FF", NAVY, NAVY, bold=True, fs=9.2)

    draw_box(1.7, 4.9, 2.7, 0.75, "İhtiyaç Yok → ALMA\n(Gereksiz harcama israf\nriski taşır — A'râf 7/31)", "#FEF2F2", CORAL, CORAL, bold=True, fs=8.5)
    draw_box(6.5, 4.9, 4.2, 0.75, "1) Ücretsiz Katman veya 1 Yıl Ücretsiz\nÖğrenci Kampanyası (TR: AI Plus) Yeterli mi?", "#F8FAFC", NAVY, bold=True, fs=8.8)

    draw_box(3.3, 3.1, 3.2, 0.85, "ÜCRETSİZ KAL / KAMPANYAYI KULLAN\n(0 TL maliyet; otomatik yenileme\niçin takvim hatırlatıcısı kur!)", "#ECFDF5", TEAL, "#065F46", bold=True, fs=8.4)
    draw_box(7.8, 3.1, 3.4, 0.85, "2) Ücretli Plan (AI Pro 869,99 TL)\nBütçeni Zorluyor mu?\n(KYK Bursunun %21,75'i)", "#FFFBEB", AMBER, "#92400E", bold=True, fs=8.4)

    draw_box(5.6, 1.15, 3.1, 0.88, "Bütçeyi Zorluyor → ALMA\n(İktisat ve öncelik sırası gereği\nücretsiz alternatiflerle devam et)", "#FEF2F2", CORAL, CORAL, bold=True, fs=8.3)
    draw_box(8.8, 1.15, 2.2, 0.88, "3) Niyet & Dürüstlük\nUygun mu?\n(Kopya/intihal YOK)\n→ MÜBAH / ALINABİLİR", "#ECFDF5", TEAL, "#065F46", bold=True, fs=8.2)

    # Oklar
    draw_arrow(3.8, 6.14, 1.9, 5.32, "Hayır", lx=2.6, ly=5.82, col=CORAL)
    draw_arrow(5.6, 6.14, 6.3, 5.32, "Evet", lx=6.25, ly=5.82, col=TEAL)

    draw_arrow(5.2, 4.52, 3.5, 3.56, "Evet", lx=4.15, ly=4.12, col=TEAL)
    draw_arrow(7.2, 4.52, 7.7, 3.56, "Hayır (Pro gerekli)", lx=8.1, ly=4.12, col=AMBER)

    draw_arrow(7.0, 2.66, 5.8, 1.62, "Evet (Zorluyor)", lx=6.05, ly=2.2, col=CORAL)
    draw_arrow(8.4, 2.66, 8.75, 1.62, "Hayır (Uygun)", lx=9.05, ly=2.2, col=TEAL)

    ax.set_title("Öğrenci İçin Fıkhî, İktisadî ve Etik Karar Ağacı (Temsili Şema)", pad=6, color=NAVY, fontsize=12.5)
    fig.subplots_adjust(bottom=0.09, top=0.92)
    add_footer(fig, "Not: Bu şema bir fetva değildir; ibâha-i asliyye, israf yasağı, niyet ve 2026 bütçe verilerine dayalı temsili karar rehberidir.")
    fig.savefig(os.path.join(OUT_DIR, "karar_agaci.png"), bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    chart_maliyet_orani()
    chart_ogrenci_ai_kullanimi()
    chart_fayda_risk()
    chart_fibonacci()
    chart_kronoloji()
    chart_enerji_su()
    chart_karar_agaci()
    print("Tum 7 grafik basariyla uretildi:", OUT_DIR)
