from config import BOT_NAME

BOT_SHORT_DESCRIPTION = (
    f"“{BOT_NAME}” konkursi 7–25-dekabr o‘tadi. iPhone 18 Pro Max va "
    "boshqa sovg‘alarni yutib olish imkoniyatiga ega bo‘ling!"
)

BOT_DESCRIPTION = (
    f"🎁 “{BOT_NAME}” dekabr konkursi\n\n"
    f"Botda ro‘yxatdan o‘ting, “{BOT_NAME}” rasmiy, “{BOT_NAME} Lifestyle” va “{BOT_NAME} LIVE” "
    "Telegram kanallariga obuna bo‘ling va sovg‘alardan birini yutib olish imkoniyatiga ega bo‘ling:\n"
    "📱 iPhone 18 Pro Max\n"
    "📺 Televizor\n"
    "🌬️ Xiaomi havo tozalagichi\n"
    "❄️ Konditsioner (eng ko‘p do‘st taklif qilgan ishtirokchiga)\n\n"
    "🗓️ Konkurs 7–25-dekabr. G‘oliblar 25-dekabr soat 17:00 da aniqlanadi.\n\n"
    "Boshlash uchun “Start” tugmasini bosing."
)

REGIONS = {
    "uz": [
        "Toshkent shahri",
        "Toshkent viloyati",
        "Andijon viloyati",
        "Buxoro viloyati",
        "Farg‘ona viloyati",
        "Jizzax viloyati",
        "Xorazm viloyati",
        "Namangan viloyati",
        "Navoiy viloyati",
        "Qashqadaryo viloyati",
        "Qoraqalpog‘iston",
        "Samarqand viloyati",
        "Sirdaryo viloyati",
        "Surxondaryo viloyati",
    ],
    "ru": [
        "г. Ташкент",
        "Ташкентская область",
        "Андижанская область",
        "Бухарская область",
        "Ферганская область",
        "Джизакская область",
        "Хорезмская область",
        "Наманганская область",
        "Навоийская область",
        "Кашкадарьинская область",
        "Каракалпакстан",
        "Самаркандская область",
        "Сырдарьинская область",
        "Сурхандарьинская область",
    ],
}

TEXTS = {
    "invited": "🎟️ Sizni {name} taklif qildi / Вас пригласил {name} / {name} invited you\n\n",
    "select_lang": "🌐 Tilni tanlang / Выберите язык / Select language",
    "uz": {
        "welcome_step1": (
            f"“{BOT_NAME}” dekabr konkursiga xush kelibsiz! 🎉\n\n"
            "Ishtirokchi bo‘lish uchun bir necha oddiy qadamni bajaring 👇\n\n"
            "1-qadam: Ism va familiyangizni kiriting (masalan: Asliddin Subxonov):"
        ),
        "invalid_name": "Iltimos, ism va familiyangizni to‘g‘ri kiriting (kamida 3 ta belgi):",
        "step2_phone": (
            "2-qadam: Telefon raqamingizni yuboring.\n\n"
            "Pastdagi «📱 Telefon raqamini yuborish» tugmasini bosing:"
        ),
        "phone_btn": "📱 Telefon raqamini yuborish",
        "invalid_phone": "Iltimos, pastdagi «📱 Telefon raqamini yuborish» tugmasi orqali raqamingizni yuboring.",
        "step3_region": "3-qadam: Yashash hududingizni tanlang:",
        "step4_channels": (
            f"4-qadam: “{BOT_NAME}” rasmiy, “{BOT_NAME} Lifestyle” va “{BOT_NAME} LIVE” "
            "Telegram kanallariga obuna bo‘ling va «✅ Tekshirish» tugmasini bosing."
        ),
        "check_btn": "✅ Tekshirish",
        "not_subscribed": "❌ Siz hali barcha kanallarga obuna bo‘lmadingiz. Iltimos, kanallarga obuna bo‘lib qayta tekshiring.",
        "registered_done": (
            "🎉 Tabriklaymiz! Siz konkursda muvaffaqiyatli ro‘yxatdan o‘tdingiz.\n\n"
            "Keyingi bosqichlar tez orada qo‘shiladi!"
        ),
    },
    "ru": {
        "welcome_step1": (
            f"Добро пожаловать на декабрьский конкурс «{BOT_NAME}»! 🎉\n\n"
            "Для участия выполните несколько простых шагов 👇\n\n"
            "Шаг 1: Введите ваше имя и фамилию (например: Аслиддин Субхонов):"
        ),
        "invalid_name": "Пожалуйста, введите корректные имя и фамилию (минимум 3 символа):",
        "step2_phone": (
            "Шаг 2: Отправьте ваш номер телефона.\n\n"
            "Нажмите кнопку «📱 Отправить номер телефона» ниже:"
        ),
        "phone_btn": "📱 Отправить номер телефона",
        "invalid_phone": "Пожалуйста, отправьте номер телефона с помощью кнопки «📱 Отправить номер телефона» ниже.",
        "step3_region": "Шаг 3: Выберите регион проживания:",
        "step4_channels": (
            f"Шаг 4: Подпишитесь на Telegram-каналы «{BOT_NAME}» официальный, «{BOT_NAME} Lifestyle» и «{BOT_NAME} LIVE» "
            "и нажмите кнопку «✅ Проверить»."
        ),
        "check_btn": "✅ Проверить",
        "not_subscribed": "❌ Вы ещё не подписались на все каналы. Пожалуйста, подпишитесь и проверьте снова.",
        "registered_done": (
            "🎉 Поздравляем! Вы успешно зарегистрировались в конкурсе.\n\n"
            "Следующие этапы будут добавлены в ближайшее время!"
        ),
    },
}
