import io
from typing import Sequence

import matplotlib

# Headless server muhiti uchun GUI backendni o'chirish
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from aiogram.types import BufferedInputFile


def generate_statistics_infographic(
    total_users: int,
    confirmed_refs: int,
    total_grants: int,
    conversion_rate: float,
    daily_growth: Sequence[tuple[str, int]],
    course_statistics: Sequence[tuple[str, int]],
) -> BufferedInputFile:
    """Adminlar uchun to'liq visual infografika rasmini generatsiya qiladi."""

    # Telegram Dark tema ranglar palitrasi
    BG_COLOR = "#0F172A"       # To'q ko'k-kulrang fon
    CARD_COLOR = "#1E293B"     # Karta foni
    TEXT_MAIN = "#F8FAFC"      # Oq asosiy matn
    TEXT_MUTED = "#94A3B8"     # Xira matn
    ACCENT_BLUE = "#38BDF8"    # Sky Blue
    ACCENT_EMERALD = "#34D399" # Zangori yashil
    ACCENT_PURPLE = "#A78BFA"  # Binafsha
    ACCENT_AMBER = "#FBBF24"   # Sariq / Amber

    fig = plt.figure(figsize=(11, 6.2), dpi=140, facecolor=BG_COLOR)

    # 1. Sarlavha va Umumiy KPI Metrikalari
    fig.text(
        0.5,
        0.93,
        "SOVG'A KURS BOTI — ASOSIY STATISTIKA",
        fontsize=15,
        fontweight="bold",
        color=TEXT_MAIN,
        ha="center",
    )

    kpi_text = (
        f"A'zolar: {total_users:,} ta   •   "
        f"Referallar: {confirmed_refs:,} ta ({conversion_rate}%)   •   "
        f"Yutuqlar: {total_grants:,} ta"
    )
    fig.text(
        0.5,
        0.87,
        kpi_text,
        fontsize=11,
        color=ACCENT_BLUE,
        ha="center",
        weight="semibold",
    )

    # 2. Subplotlar (Chapda: Donut yoki Taqsimot, O'ngda: Kunlik o'sish ustunli grafigi)
    gs = fig.add_gridspec(1, 2, left=0.08, right=0.92, top=0.80, bottom=0.12, wspace=0.25)

    # --- CHAP SUBPLOT: Kurslar yoki Foydalanuvchilar holati (Donut Chart) ---
    ax_left = fig.add_subplot(gs[0, 0])
    ax_left.set_facecolor(CARD_COLOR)

    if course_statistics and any(c[1] > 0 for c in course_statistics):
        labels = [c[0][:15] + ("..." if len(c[0]) > 15 else "") for c in course_statistics]
        values = [c[1] for c in course_statistics]
        title_left = "Kurslar ochilishi ulushi"
    else:
        # Standart referal konversiya nisbati
        direct_users = max(0, total_users - confirmed_refs)
        labels = ["Referal orqali", "To'g'ridan-to'g'ri", "Kurs yutganlar"]
        values = [confirmed_refs, direct_users, total_grants]
        if sum(values) == 0:
            values = [1, 1, 1]
            labels = ["Referallar", "A'zolar", "Yutuqlar"]
        title_left = "A'zolar tarkibi"

    colors = [ACCENT_EMERALD, ACCENT_BLUE, ACCENT_PURPLE, ACCENT_AMBER]
    wedges, texts, autotexts = ax_left.pie(
        values,
        labels=labels,
        colors=colors[: len(values)],
        autopct="%1.1f%%",
        startangle=140,
        pctdistance=0.75,
        wedgeprops=dict(width=0.45, edgecolor=BG_COLOR, linewidth=2),
    )

    for text in texts:
        text.set_color(TEXT_MUTED)
        text.set_fontsize(9)
    for autotext in autotexts:
        autotext.set_color(TEXT_MAIN)
        autotext.set_fontweight("bold")
        autotext.set_fontsize(10)

    ax_left.set_title(title_left, color=TEXT_MAIN, fontsize=12, fontweight="bold", pad=12)

    # --- O'NG SUBPLOT: So'nggi 7 kunlik a'zolar o'sish dinamikasi (Bar Chart) ---
    ax_right = fig.add_subplot(gs[0, 1])
    ax_right.set_facecolor(BG_COLOR)

    days_labels = [item[0] for item in daily_growth] if daily_growth else ["Hafta"]
    days_values = [item[1] for item in daily_growth] if daily_growth else [0]

    bars = ax_right.bar(
        days_labels,
        days_values,
        color=ACCENT_BLUE,
        width=0.55,
        edgecolor=ACCENT_EMERALD,
        linewidth=1,
        alpha=0.9,
    )

    # Ustunlar ustiga sonlarni chiqarish
    max_val = max(days_values) if days_values else 1
    for bar in bars:
        height = bar.get_height()
        ax_right.annotate(
            f"{int(height)}",
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            va="bottom",
            color=TEXT_MAIN,
            fontsize=9,
            fontweight="bold",
        )

    ax_right.set_ylim(0, max(max_val * 1.25, 4))
    ax_right.set_title("So'nggi 7 kunlik o'sish", color=TEXT_MAIN, fontsize=12, fontweight="bold", pad=12)
    ax_right.tick_params(colors=TEXT_MUTED, labelsize=9)
    ax_right.spines["top"].set_visible(False)
    ax_right.spines["right"].set_visible(False)
    ax_right.spines["left"].set_color("#334155")
    ax_right.spines["bottom"].set_color("#334155")
    ax_right.grid(axis="y", linestyle="--", alpha=0.15, color=TEXT_MUTED)

    # Rasm baytlarini yig'ish
    buf = io.BytesIO()
    plt.savefig(buf, format="png", bbox_inches="tight", facecolor=BG_COLOR)
    plt.close(fig)
    buf.seek(0)

    return BufferedInputFile(buf.getvalue(), filename="statistics_infographic.png")
