import logging

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from bot.db.repositories import Repository
from bot.keyboards.admin import admin_reply_kb, wizard_kb
from bot.states.admin import AdminForm as Form
from bot.utils.emojis import set_custom_emoji

log = logging.getLogger(__name__)

router = Router()

# Sozlanadigan 12 ta asosiy qahramon emojilar ro'yxati
WIZARD_EMOJIS: list[tuple[str, str, str]] = [
    ("gift", "Sovg‘a / Yutuq kursi", "🎁"),
    ("fire", "Olov / Aksiya / Motivatsiya", "🔥"),
    ("lightning", "Chaqmoq / Eslatma / Progress", "⚡"),
    ("grad", "Qalpoqcha / Kurs / Ta’lim", "🎓"),
    ("rocket", "Raketa / Ulashish / Boshlash", "🚀"),
    ("trophy", "Kubok / Barcha kurslar ochildi", "🏆"),
    ("crown", "Toj / Admin paneli", "👑"),
    ("chart", "Statistika / Natijalar", "📊"),
    ("shield", "Qalqon / Xavfsizlik tekshiruvi", "🛡"),
    ("check", "Tasdiq / Ochilgan kurslar", "✅"),
    ("warning", "Ogohlantirish / Referal chiqishi", "⚠️"),
    ("party", "Tabriklash / Do‘st qo‘shilishi", "🎉"),
    ("back", "Orqaga qaytish", "🔙"),
    ("terms", "Asosiy shartlar / Qoidalar", "📜"),
    ("bot_online", "Bot ishga tushishi (Online)", "🟢"),
    ("bot_offline", "Bot to‘xtatilishi (Offline)", "🔴"),
    ("enter_course", "Kursga kirish tugmasi", "🎓"),
    ("lock", "Qulf / Ochilmagan kurs", "🔒"),
    ("book", "Kitob / Kurslar holati", "📚"),
    ("users", "Do‘stlar / Takliflar soni", "👥"),
]


def make_step_text(step_idx: int, prefix_note: str = "") -> str:
    key, label, fallback = WIZARD_EMOJIS[step_idx]
    total = len(WIZARD_EMOJIS)
    lines = []
    if prefix_note:
        lines.append(prefix_note)
    lines.extend([
        f"📌 <b>{step_idx + 1}/{total}-qadam:</b> {fallback} <b>{label}</b>\n",
        f"<i>Iltimos, ushbu o‘rin uchun maxsus yaratgan Telegram Premium custom emojingizni yuboring:</i>",
    ])
    return "\n".join(lines)


@router.message(Command("setemojis"))
@router.message(F.text == "✨ Emojilarni sozlash")
async def start_emoji_wizard(message: Message, state: FSMContext) -> None:
    """Qadam-baqadam emojilarni sozlash ustasini boshlaydi."""
    await state.clear()
    await state.set_state(Form.custom_emoji_step)
    await state.update_data(wizard_step=0, saved_count=0)

    header = (
        "✨ <b>Custom Emojilarni Sozlash Ustasiga xush kelibsiz!</b>\n\n"
        "Siz yaratgan maxsus Telegram Premium animatsiyali emojilarni navbat bilan sozlaymiz.\n"
        "Har bir qadamda so‘ralgan emojini botga xabar qilib yuboring.\n"
        "────────────────────\n"
    )
    text = make_step_text(0, prefix_note=header)
    await message.answer(text, reply_markup=wizard_kb())


@router.callback_query(Form.custom_emoji_step, F.data == "emoji_wiz_cancel")
async def cancel_emoji_wizard(call: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await call.answer("Sozlash bekor qilindi.")
    await call.message.edit_text("❌ <b>Custom emojilarni sozlash bekor qilindi.</b>")
    await call.message.answer("Asosiy panel:", reply_markup=admin_reply_kb())


@router.callback_query(Form.custom_emoji_step, F.data == "emoji_wiz_skip")
async def skip_emoji_step(call: CallbackQuery, state: FSMContext) -> None:
    data = await state.get_data()
    step_idx = data.get("wizard_step", 0) + 1
    total = len(WIZARD_EMOJIS)

    if step_idx >= total:
        saved = data.get("saved_count", 0)
        await state.clear()
        await call.answer("Sozlash yakunlandi!")
        await call.message.edit_text(
            f"🎉 <b>Custom emojilarni sozlash yakunlandi!</b>\n\n"
            f"Jami <b>{saved} ta</b> yangi custom emoji muvaffaqiyatli biriktirildi! ✨"
        )
        await call.message.answer("Asosiy panel:", reply_markup=admin_reply_kb())
        return

    await state.update_data(wizard_step=step_idx)
    await call.answer("Keyingi qadamga o‘tildi ⏭")
    text = make_step_text(step_idx)
    await call.message.edit_text(text, reply_markup=wizard_kb())


@router.message(Form.custom_emoji_step)
async def process_emoji_step(
    message: Message, state: FSMContext, repo: Repository
) -> None:
    data = await state.get_data()
    step_idx = data.get("wizard_step", 0)
    saved_count = data.get("saved_count", 0)
    total = len(WIZARD_EMOJIS)

    if step_idx >= total:
        await state.clear()
        await message.answer("Sozlash allaqachon yakunlangan.", reply_markup=admin_reply_kb())
        return

    # Custom emojini xabardan aniqlash
    custom_entities = [
        e for e in (message.entities or []) if e.type == "custom_emoji"
    ]

    if not custom_entities:
        await message.answer(
            "⚠️ <b>Bu xabarda Telegram Premium custom emoji topilmadi!</b>\n\n"
            "Iltimos, stiker/emoji paneldan maxsus to‘plamingizdagi emojini yuboring "
            "yoki pastdagi <b>«⏭ O‘tkazib yuborish»</b> tugmasini bosing:",
            reply_markup=wizard_kb(),
        )
        return

    emoji_id = str(custom_entities[0].custom_emoji_id)
    key, label, fallback = WIZARD_EMOJIS[step_idx]

    # Bazaga saqlash va joriy xotirani yangilash
    await repo.save_custom_emoji(key, emoji_id)
    set_custom_emoji(key, emoji_id)
    saved_count += 1

    next_step = step_idx + 1

    if next_step >= total:
        await state.clear()
        await message.answer(
            f"🎉 <b>Tabriklaymiz! Barcha custom emojilar muvaffaqiyatli sozlandi!</b>\n\n"
            f"Jami <b>{saved_count} ta</b> maxsus animatsiyali emoji botga ulandi.\n"
            f"Endi botingiz to‘liq sizning yangi emojilaringiz bilan ishlaydi! 🚀",
            reply_markup=admin_reply_kb(),
        )
        return

    await state.update_data(wizard_step=next_step, saved_count=saved_count)
    note = (
        f"✅ <b>{label}</b> uchun emoji saqlandi: "
        f"<tg-emoji emoji-id=\"{emoji_id}\">{fallback}</tg-emoji>\n"
        f"────────────────────\n"
    )
    text = make_step_text(next_step, prefix_note=note)
    await message.answer(text, reply_markup=wizard_kb())
