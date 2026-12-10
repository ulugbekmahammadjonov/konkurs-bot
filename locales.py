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

MENU_BUTTONS = {
    "uz": {
        "profile": "👤 Profil",
        "invite": "🎟️ Taklifnoma",
        "rating": "🏆 Reyting",
        "prizes": "🎁 Sovg‘alar",
        "rules": "📜 Tanlov shartlari",
    },
    "ru": {
        "profile": "👤 Профиль",
        "invite": "🎟️ Приглашение",
        "rating": "🏆 Рейтинг",
        "prizes": "🎁 Призы",
        "rules": "📜 Условия конкурса",
    },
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
            "4-qadam: Quyidagi Telegram kanallarga obuna bo‘ling va «✅ Tekshirish» tugmasini bosing."
        ),
        "check_btn": "✅ Tekshirish",
        "not_subscribed": "❌ Siz hali barcha kanallarga obuna bo‘lmadingiz. Iltimos, kanallarga obuna bo‘lib qayta tekshiring.",
        "registered_done": (
            "🎉 Tabriklaymiz! Siz konkurs ishtirokchisisiz.\n\n"
            "25-dekabr kuni iPhone 18 Pro Max, televizor yoki Xiaomi havo tozalagichini yutib olish imkoniyatingiz bor!\n\n"
            "🎟️ Qo‘shimcha sovg‘a: menyudan «Taklifnoma» tugmasini bosing va do‘stlaringizni taklif qiling. "
            "Eng ko‘p do‘st taklif qilgan ishtirokchi konditsioner yutadi.\n\n"
            "📜 Konkurs qoidalari «Tanlov shartlari» bo‘limida.\n\n"
            "❗️ Natijalar e’lon qilinguncha kanallardan chiqmang, aksi holda g‘oliblar ro‘yxatiga kiritilmaysiz."
        ),
        "main_menu_welcome": "Asosiy menyuga xush kelibsiz! Quyidan birini tanlang:",
        "profile": (
            "👤 Sizning profilingiz\n\n"
            "Ism va familiya: {full_name}\n"
            "Telefon raqami: {phone}\n"
            "Yashash hududi: {region}\n"
            "Taklif kodi: {ref_code}\n\n"
            "📊 Takliflaringiz:\n"
            "Jami taklif qilinganlar: {total} ta\n"
            "Hisoblangan (kanallarga obuna bo‘lganlar): {counted} ta\n"
            "Hisoblanmagan (obuna bo‘lmaganlar): {uncounted} ta"
        ),
        "invite": (
            "🎟️ Sizning shaxsiy havolangiz:\n"
            "{ref_link}\n\n"
            "Havolani do‘stlaringizga yuboring. Do‘stingiz bot orqali ro‘yxatdan o‘tib, "
            "barcha kanallarga obuna bo‘lsa, sizga 1 ball qo‘shiladi.\n\n"
            "🏆 25-dekabr soat 12:00 gacha eng ko‘p ball to‘plagan ishtirokchi konditsioner yutadi!"
        ),
        "share_btn": "📥 Havolani ulashish",
        "share_text": f"“{BOT_NAME}” dekabr konkursida qatnashing va iPhone 18 Pro Max hamda boshqa sovg‘alarni yutib oling!",
        "rating_header": "🏆 Do‘st taklifi reytingi\n(25-dekabr soat 12:00 da yopiladi)\n\n",
        "rating_empty": "Hozircha reytingda ishtirokchilar yo‘q.\n",
        "rating_footer": "\nSizning o‘rningiz: {rank}, ballaringiz: {points}",
        "prizes": (
            "🎁 Konkursda quyidagi sovg‘alar o‘ynaladi:\n\n"
            "🎲 Asosiy o‘yin (random, barcha ishtirokchilar orasida):\n"
            "📱 iPhone 18 Pro Max — bosh sovrin\n"
            "📺 Televizor\n"
            "🌬️ Xiaomi Smart Air Purifier 4 Lite havo tozalagichi\n\n"
            "🏆 Do‘st taklifi reytingi:\n"
            "❄️ 1-o‘rin: konditsioner\n\n"
            "📅 G‘oliblar 25-dekabr soat 17:00 da e’lon qilinadi."
        ),
        "rules": (
            "📜 KONKURSNING RASMIY QOIDALARI\n\n"
            "🎲 Asosiy o‘yin:\n"
            "1️⃣ Botda ro‘yxatdan o‘ting: ism-familiya, telefon raqami va yashash hududi.\n"
            "2️⃣ Telegram kanallariga obuna bo‘ling.\n"
            "3️⃣ Ro‘yxatdan o‘tish 7-dekabrdan 25-dekabr soat 12:00 gacha ochiq.\n"
            "4️⃣ G‘oliblar 25-dekabr soat 17:00 da random orqali aniqlanadi, jarayon video bilan e’lon qilinadi.\n"
            "5️⃣ Natijalar e’lon qilinganda kanallarga obuna bo‘lmagan ishtirokchi g‘olib deb topilmaydi.\n\n"
            "🏆 Do‘st taklifi reytingi:\n"
            "• «Taklifnoma» bo‘limidagi shaxsiy havolangizni do‘stlaringizga yuboring.\n"
            "• Do‘stingiz bot orqali ro‘yxatdan o‘tib, barcha kanallarga obuna bo‘lsa, sizga 1 ball beriladi.\n"
            "• Reyting 25-dekabr soat 12:00 da yopiladi. Eng ko‘p ball to‘plagan ishtirokchi konditsioner yutadi.\n\n"
            "👤 Kim qatnasha oladi:\n"
            "• O‘zbekiston fuqarolari, 16 yoshdan katta.\n"
            "• Bir kishi faqat bitta sovg‘a yutadi.\n\n"
            "🚫 Taqiqlar:\n"
            "• Bir kishining bir nechta akkaunt yoki virtual raqam orqali qatnashishi taqiqlanadi.\n"
            "• Nakrutka yoki firibgarlik aniqlansa, ishtirokchi ogohlantirishsiz chetlatiladi.\n\n"
            "🔒 Shaxsiy ma’lumotlar:\n"
            "Ism-familiya, telefon raqami va hudud faqat konkurs o‘tkazish, g‘oliblar bilan bog‘lanish va sovg‘alarni topshirish uchun ishlatiladi "
            "va uchinchi shaxslarga berilmaydi. Ro‘yxatdan o‘tib, siz shu qoidalarga rozilik bildirasiz.\n\n"
            "🎁 Sovg‘alarni topshirish:\n"
            f"G‘oliblar bilan “{BOT_NAME}” jamoasi ko‘rsatilgan telefon raqami orqali bog‘lanadi."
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
            "Шаг 4: Подпишитесь на указанные Telegram-каналы и нажмите кнопку «✅ Проверить»."
        ),
        "check_btn": "✅ Проверить",
        "not_subscribed": "❌ Вы ещё не подписались на все каналы. Пожалуйста, подпишитесь и проверьте снова.",
        "registered_done": (
            "🎉 Поздравляем! Вы участник конкурса.\n\n"
            "25 декабря у вас есть шанс выиграть iPhone 18 Pro Max, телевизор или очиститель воздуха Xiaomi!\n\n"
            "🎟️ Дополнительный приз: нажмите «Приглашение» в меню и приглашайте друзей. "
            "Участник, пригласивший больше всех друзей, выиграет кондиционер.\n\n"
            "📜 Правила конкурса в разделе «Условия конкурса».\n\n"
            "❗️ Не выходите из каналов до объявления результатов, иначе вы не будете включены в список победителей."
        ),
        "main_menu_welcome": "Добро пожаловать в главное меню! Выберите один из пунктов ниже:",
        "profile": (
            "👤 Ваш профиль\n\n"
            "Имя и фамилия: {full_name}\n"
            "Номер телефона: {phone}\n"
            "Регион проживания: {region}\n"
            "Код приглашения: {ref_code}\n\n"
            "📊 Ваши приглашения:\n"
            "Всего приглашено: {total}\n"
            "Засчитано (подписались на все каналы): {counted}\n"
            "Не засчитано (не подписались): {uncounted}"
        ),
        "invite": (
            "🎟️ Ваша персональная ссылка:\n"
            "{ref_link}\n\n"
            "Отправьте ссылку друзьям. Когда друг зарегистрируется через бота и подпишется на все каналы, "
            "вам будет начислен 1 балл.\n\n"
            "🏆 Участник, набравший больше всех баллов до 25 декабря 12:00, выиграет кондиционер!"
        ),
        "share_btn": "📥 Поделиться ссылкой",
        "share_text": f"Участвуйте в декабрьском конкурсе «{BOT_NAME}» и выиграйте iPhone 18 Pro Max и другие призы!",
        "rating_header": "🏆 Рейтинг приглашений друзей\n(закрывается 25 декабря в 12:00)\n\n",
        "rating_empty": "Пока в рейтинге нет участников.\n",
        "rating_footer": "\nВаше место: {rank}, ваши баллы: {points}",
        "prizes": (
            "🎁 В конкурсе разыгрываются следующие призы:\n\n"
            "🎲 Основной розыгрыш (рандом среди всех участников):\n"
            "📱 iPhone 18 Pro Max — главный приз\n"
            "📺 Телевизор\n"
            "🌬️ Очиститель воздуха Xiaomi Smart Air Purifier 4 Lite\n\n"
            "🏆 Рейтинг приглашений:\n"
            "❄️ 1-е место: кондиционер\n\n"
            "📅 Победители будут объявлены 25 декабря в 17:00."
        ),
        "rules": (
            "📜 ОФИЦИАЛЬНЫЕ ПРАВИЛА КОНКУРСА\n\n"
            "🎲 Основной розыгрыш:\n"
            "1️⃣ Зарегистрируйтесь в боте: имя и фамилия, номер телефона и регион.\n"
            "2️⃣ Подпишитесь на Telegram-каналы.\n"
            "3️⃣ Регистрация открыта с 7 декабря по 25 декабря 12:00.\n"
            "4️⃣ Победители определяются 25 декабря в 17:00 случайным образом с публикацией видео.\n"
            "5️⃣ Участник, отписавшийся от каналов к моменту подведения итогов, не может стать победителем.\n\n"
            "🏆 Рейтинг приглашений:\n"
            "• Отправляйте персональную ссылку из раздела «Приглашение» друзьям.\n"
            "• За каждого друга, прошедшего регистрацию и подписавшегося на все каналы, начисляется 1 балл.\n"
            "• Рейтинг закрывается 25 декабря в 12:00. Победитель получает кондиционер.\n\n"
            "👤 Кто может участвовать:\n"
            "• Граждане Узбекистана старше 16 лет.\n"
            "• Один человек может выиграть только один приз.\n\n"
            "🚫 Запреты:\n"
            "• Запрещено участие одного лица с нескольких аккаунтов или виртуальных номеров.\n"
            "• При выявлении накрутки или мошенничества участник дисквалифицируется без предупреждения.\n\n"
            "🔒 Персональные данные:\n"
            "Имя, номер телефона и регион используются исключительно для проведения конкурса и связи с победителями.\n\n"
            "🎁 Вручение призов:\n"
            f"Команда «{BOT_NAME}» свяжется с победителями по указанному номеру телефона."
        ),
    },
}
