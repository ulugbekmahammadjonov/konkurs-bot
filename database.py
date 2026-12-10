import secrets
import aiosqlite

_REF_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"


def _generate_ref_code(length: int = 8) -> str:
    return "".join(secrets.choice(_REF_ALPHABET) for _ in range(length))


class Database:
    def __init__(self, db_path: str) -> None:
        self.db_path = db_path

    async def init(self) -> None:
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    user_id INTEGER PRIMARY KEY,
                    username TEXT,
                    first_name TEXT,
                    language TEXT DEFAULT 'uz',
                    full_name TEXT,
                    phone TEXT,
                    region TEXT,
                    invited_by INTEGER,
                    ref_code TEXT UNIQUE,
                    is_registered INTEGER DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            # Eski bazalar uchun ref_code ustuni yo'q bo'lsa qo'shish
            async with db.execute("PRAGMA table_info(users)") as cursor:
                columns = {row[1] for row in await cursor.fetchall()}
            if "ref_code" not in columns:
                await db.execute("ALTER TABLE users ADD COLUMN ref_code TEXT")
                await db.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_users_ref_code ON users(ref_code)")
            await db.commit()

    async def upsert_user_start(
        self, user_id: int, username: str | None, first_name: str | None, invited_by: int | None
    ) -> None:
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("SELECT ref_code, invited_by FROM users WHERE user_id = ?", (user_id,)) as cursor:
                existing = await cursor.fetchone()

            ref_code = existing["ref_code"] if existing and existing["ref_code"] else _generate_ref_code()
            inviter_to_set = invited_by if invited_by and invited_by != user_id else None

            if existing:
                # Agar foydalanuvchi avval taklif qilinmagan bo'lsa, invited_by ni saqlaymiz
                final_inviter = existing["invited_by"] if existing["invited_by"] else inviter_to_set
                await db.execute(
                    """
                    UPDATE users
                    SET username = ?, first_name = ?, ref_code = ?, invited_by = ?
                    WHERE user_id = ?
                    """,
                    (username, first_name, ref_code, final_inviter, user_id),
                )
            else:
                await db.execute(
                    """
                    INSERT INTO users (user_id, username, first_name, invited_by, ref_code)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (user_id, username, first_name, inviter_to_set, ref_code),
                )
            await db.commit()

    async def get_user(self, user_id: int) -> dict | None:
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("SELECT * FROM users WHERE user_id = ?", (user_id,)) as cursor:
                row = await cursor.fetchone()
                return dict(row) if row else None

    async def get_user_by_ref_code(self, ref_code: str) -> dict | None:
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("SELECT * FROM users WHERE ref_code = ?", (ref_code.upper(),)) as cursor:
                row = await cursor.fetchone()
                return dict(row) if row else None

    async def ensure_ref_code(self, user_id: int) -> str:
        user = await self.get_user(user_id)
        if user and user.get("ref_code"):
            return user["ref_code"]
        code = _generate_ref_code()
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("UPDATE users SET ref_code = ? WHERE user_id = ?", (code, user_id))
            await db.commit()
        return code

    async def set_language(self, user_id: int, lang: str) -> None:
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("UPDATE users SET language = ? WHERE user_id = ?", (lang, user_id))
            await db.commit()

    async def set_full_name(self, user_id: int, full_name: str) -> None:
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("UPDATE users SET full_name = ? WHERE user_id = ?", (full_name, user_id))
            await db.commit()

    async def set_phone(self, user_id: int, phone: str) -> None:
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("UPDATE users SET phone = ? WHERE user_id = ?", (phone, user_id))
            await db.commit()

    async def set_region(self, user_id: int, region: str) -> None:
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("UPDATE users SET region = ? WHERE user_id = ?", (region, user_id))
            await db.commit()

    async def complete_registration(self, user_id: int) -> None:
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("UPDATE users SET is_registered = 1 WHERE user_id = ?", (user_id,))
            await db.commit()

    async def get_referral_stats(self, user_id: int) -> tuple[int, int, int]:
        async with aiosqlite.connect(self.db_path) as db:
            async with db.execute(
                """
                SELECT
                    COUNT(*) AS total,
                    COALESCE(SUM(CASE WHEN is_registered = 1 THEN 1 ELSE 0 END), 0) AS counted
                FROM users
                WHERE invited_by = ?
                """,
                (user_id,),
            ) as cursor:
                row = await cursor.fetchone()
                total = row[0] if row else 0
                counted = row[1] if row else 0
                return total, counted, max(0, total - counted)

    async def get_leaderboard(self, limit: int = 10) -> list[dict]:
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                """
                SELECT
                    u.user_id,
                    COALESCE(u.full_name, u.first_name, 'Ishtirokchi') AS name,
                    COUNT(r.user_id) AS points
                FROM users u
                JOIN users r ON r.invited_by = u.user_id AND r.is_registered = 1
                WHERE u.is_registered = 1
                GROUP BY u.user_id
                ORDER BY points DESC, u.created_at ASC
                LIMIT ?
                """,
                (limit,),
            ) as cursor:
                return [dict(row) for row in await cursor.fetchall()]

    async def get_user_rank_and_points(self, user_id: int) -> tuple[int | None, int]:
        async with aiosqlite.connect(self.db_path) as db:
            async with db.execute(
                "SELECT COUNT(*) FROM users WHERE invited_by = ? AND is_registered = 1",
                (user_id,),
            ) as cursor:
                row = await cursor.fetchone()
                points = row[0] if row else 0

            if points == 0:
                return None, 0

            async with db.execute(
                """
                SELECT COUNT(*) + 1
                FROM (
                    SELECT u.user_id, COUNT(r.user_id) AS pts, u.created_at
                    FROM users u
                    JOIN users r ON r.invited_by = u.user_id AND r.is_registered = 1
                    WHERE u.is_registered = 1
                    GROUP BY u.user_id
                ) sub
                WHERE sub.pts > ?
                """,
                (points,),
            ) as cursor:
                rank_row = await cursor.fetchone()
                return (rank_row[0] if rank_row else 1), points

    async def get_admin_stats(self) -> tuple[int, int]:
        async with aiosqlite.connect(self.db_path) as db:
            async with db.execute(
                """
                SELECT
                    COUNT(*) AS total,
                    COALESCE(SUM(CASE WHEN is_registered = 1 THEN 1 ELSE 0 END), 0) AS registered
                FROM users
                """
            ) as cursor:
                row = await cursor.fetchone()
                return (row[0] if row else 0), (row[1] if row else 0)

    async def get_recent_users(self, limit: int = 20) -> list[dict]:
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                """
                SELECT user_id, username, first_name, full_name, phone, region, is_registered, created_at
                FROM users
                ORDER BY created_at DESC
                LIMIT ?
                """,
                (limit,),
            ) as cursor:
                return [dict(row) for row in await cursor.fetchall()]

    async def get_all_users(self) -> list[dict]:
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                """
                SELECT user_id, username, first_name, full_name, phone, region, language, is_registered, created_at
                FROM users
                ORDER BY created_at DESC
                """
            ) as cursor:
                return [dict(row) for row in await cursor.fetchall()]

    async def get_random_winner(self) -> dict | None:
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                """
                SELECT user_id, username, first_name, full_name, phone, region
                FROM users
                WHERE is_registered = 1
                ORDER BY RANDOM()
                LIMIT 1
                """
            ) as cursor:
                row = await cursor.fetchone()
                return dict(row) if row else None
