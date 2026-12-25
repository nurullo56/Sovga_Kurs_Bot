def invite_post_text(tiers: str, deadline: str, link: str) -> str:
    return (
        "🔥 <b>Bepul kurslar!</b>\n"
        "Ko‘proq taklif qiling, ko‘proq kurs oching:\n\n"
        f"{tiers}\n\n"
        f"⏳ Muddat: {deadline} gacha\n\n"
        f"👉 {link}"
    )


def reminder_text(days: int, title: str, need: int) -> str:
    return (
        f"⏳ <b>Aksiya tugashiga {days} kun qoldi!</b>\n\n"
        f"Sizga <b>{title}</b> kursini ochish uchun yana "
        f"<b>{need}</b> ta do‘stingizni taklif qilish kifoya.\n\n"
        "Ulgurib qoling! Do‘stlaringizga yuboring 👇"
    )


def ref_joined_text(
    invited: int, nearest_title: str | None = None, need: int | None = None
) -> str:
    msg = f"🎉 Yangi do‘stingiz qo‘shildi!\n\nJami: {invited} ta."
    if nearest_title and need is not None:
        msg += f"\nKeyingi kurs — <b>{nearest_title}</b> ({need} ta qoldi)."
    return msg
