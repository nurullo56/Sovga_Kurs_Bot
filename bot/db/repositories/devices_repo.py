from bot.db.repositories.base_repo import BaseRepository


class DevicesRepoMixin(BaseRepository):
    async def is_user_device_verified(self, user_id: int) -> bool:
        """Foydalanuvchi qurilma tekshiruvidan o'tganligini tekshiradi."""
        row = await self._one(
            "SELECT user_id FROM user_devices WHERE user_id = ?",
            user_id,
        )
        return row is not None

    async def register_device(self, user_id: int, device_id: str) -> bool:
        """
        Qurilmani ro'yxatga oladi.
        Agar qurilma ilgari boshqa user tomonidan ishlatilgan bo'lsa,
        is_multi_account=1 belgilanadi va False qaytadi (soxta taklif deb baholanadi).
        Agar birinchi marta bo'lsa, True qaytadi.
        """
        existing = await self._one(
            "SELECT user_id FROM user_devices WHERE device_id = ? AND user_id != ?",
            device_id,
            user_id,
        )
        is_multi = 1 if existing else 0

        await self._run(
            """
            INSERT OR REPLACE INTO user_devices (user_id, device_id, is_multi_account, created_at)
            VALUES (?, ?, ?, unixepoch())
            """,
            user_id,
            device_id,
            is_multi,
        )

        return not bool(is_multi)

    async def cancel_fake_referral(self, invitee_id: int) -> None:
        """Multi-akk holatida soxta referal yozuvini bekor qiladi."""
        await self._run(
            "DELETE FROM referrals WHERE invitee_id = ?",
            invitee_id,
        )
