"""Builds the Slots section in English (site root) and Russian (/ru/):
slots.html (the hub) and one page per game. Edit the texts below, then run from the repo root:
    python scripts/build_slots.py
Art and video come from assets/slots/<game>/ (see scripts/prepare_slots.py). Needs Pillow.
Every text is a pair (English, Russian).
"""
import hashlib
import html
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://mikitauiux.github.io"
V = "15"  # same number as in build_cases.py: bump when styles.css / slots.css / main.js change
CV = "https://drive.google.com/file/d/1NTE3bZizyj5bP6LSe6BAsHyuyQnJgQY2/view?usp=sharing"
e = html.escape

UI = {
    "en": dict(
        nav=[("index.html#work", "Work"), ("slots.html", "Slots"), ("marketing.html", "Marketing"), ("index.html#impact", "Impact"), ("index.html#experience", "Experience")],
        contact="Contact", status="Open to work", back="← All slots", slot="Slot", next="(Next slot)", cursor_next="Next",
        contact_label="(Contact) — Need a slot game or game art?", talk=("Let's", "talk"), city="Wroclaw", mail="Email", cv="CV ↗",
        open="Open", open_case="Open the case →", gameplay="gameplay", phone="gameplay on a phone",
        note="Gameplay is recorded in demo mode: the amounts on screen are not real winnings. RTP is given by the games' outcome tables. For an 18+ audience.",
    ),
    "ru": dict(
        nav=[("index.html#work", "Работы"), ("slots.html", "Слоты"), ("marketing.html", "Маркетинг"), ("index.html#impact", "Результаты"), ("index.html#experience", "Опыт")],
        contact="Контакты", status="Открыт к работе", back="← Все слоты", slot="Слот", next="(Следующий слот)", cursor_next="Далее",
        contact_label="(Контакты) — Нужен слот или игровой арт?", talk=("Пиши", "мне"), city="Вроцлав", mail="Почта", cv="Резюме ↗",
        open="Открыть", open_case="Открыть кейс →", gameplay="геймплей", phone="геймплей на телефоне",
        note="Геймплей записан в демо-режиме: суммы на экране не являются реальными выигрышами. RTP указан по таблицам исходов игр. Для аудитории 18+.",
    ),
}

HUB = dict(
    title=("Slot games", "Слоты"),
    eyebrow=("(Slots) — game design, math, art, build", "(Слоты) — геймдизайн, математика, арт, сборка"),
    lead=("Four slot games I took from the first idea to a playable build. Mechanics, math, art, animation, interface and code: the whole path is mine.",
          "Четыре слота, которые я провёл от первой идеи до играбельной сборки. Механика, математика, арт, анимация, интерфейс и код: весь путь мой."),
    desc=("Four slot games by Mikita Yurkevich: Hot Queen, Gangsta Mob, Candy Lab and Midnight Mail. Mechanics, math, art, animation, UI and build, with gameplay video.",
          "Четыре слота Микиты Юркевича: Hot Queen, Gangsta Mob, Candy Lab и Midnight Mail. Механика, математика, арт, анимация, UI и сборка, с записью геймплея."),
    stats=[(("", "4", ""), ("Games, two of them released on Stake", "Игры, две из них вышли на Stake")),
           (("", "36", ""), ("Game modes with their own outcome tables", "Игровых режимов со своими таблицами исходов")),
           (("", "50", " 000×"), ("Highest max win, in three of the four games", "Самый большой максимальный выигрыш, в трёх играх из четырёх"))],
    steps_title=("From idea<br />to release", "От идеи<br />до релиза"),
    steps=[
        (("Idea & mechanics", "Идея и механика"),
         ("Theme, core loop and bonus rules. A playable prototype comes before any final art.",
          "Тема, основной цикл и правила бонусов. Играбельный прототип появляется раньше финального арта.")),
        (("Math", "Математика"),
         ("RTP, volatility and max win. Outcome tables for Stake Engine, with an independent recount of every row.",
          "RTP, волатильность и максимальный выигрыш. Таблицы исходов для Stake Engine с независимым пересчётом каждой строки.")),
        (("Art", "Арт"),
         ("Hero, symbols, backgrounds, logo and win screens in one style. Image models, Blender and manual clean-up.",
          "Герой, символы, фоны, логотип и экраны побед в одном стиле. Нейросети, Blender и ручная доводка.")),
        (("Motion & sound", "Анимация и звук"),
         ("Cascades, bonus anticipation, transitions and big wins. Layered characters, PixiJS and Spine.",
          "Каскады, ожидание бонуса, переходы и крупные выигрыши. Персонажи по слоям, PixiJS и Spine.")),
        (("Interface", "Интерфейс"),
         ("HUD, bet and bonus menus, game rules. Desktop, popout and phone layouts, turbo and autoplay.",
          "HUD, меню ставки и бонусов, правила игры. Раскладки для десктопа, popout и телефона, турбо и автоигра.")),
        (("Build & release", "Сборка и релиз"),
         ("A client that replays server outcomes and never calculates a win. Replay, social-casino wording, upload package.",
          "Клиент воспроизводит исходы сервера и сам не считает выигрыш. Повтор раунда, формулировки для социальных казино, пакет загрузки.")),
    ],
    how_label=("(How I work)", "(Как я работаю)"),
    how=("I direct AI tools the way an art director directs a team. Image models draw, Claude Code and Codex write code. I set the task, check the result and decide what ships.",
         "Я управляю ИИ-инструментами так, как арт-директор управляет командой. Нейросети рисуют, Claude Code и Codex пишут код. Я ставлю задачу, проверяю результат и решаю, что идёт в игру."),
    tools_label=("(Tools)", "(Инструменты)"),
    tools=["ChatGPT", "Gemini", "ComfyUI", "Blender", "Photoshop", "Spine", "PixiJS", "Claude Code", "Codex", "Figma", "Stake Engine"],
)

SOLO = ("Solo: game design, math, art direction, animation, UI, build", "Один: геймдизайн, математика, арт-дирекшен, анимация, UI, сборка")
PLATFORMS = (("Platforms", "Платформы"), ("Desktop · Mobile · Stake Engine", "Десктоп · Мобайл · Stake Engine"))
PHONE_TITLE = ("Same game<br />in the hand", "Та же игра<br />в руке")

SLOTS = [
    dict(
        slug="hot-queen", idx="01", accent="#4fd8e6", dark="#062a36", year="2026", title="Hot Queen",
        tagline=("Underwater cluster slot. Concept, math, art, animation and build", "Подводный кластерный слот. Концепт, математика, арт, анимация и сборка"),
        card=("An underwater palace and its mistress. A 6×5 board with clusters and cascades, where pearls raise a wave that leaves multiplied symbols behind.",
              "Подводный дворец и его хозяйка. Поле 6×5 с кластерами и каскадами, где жемчуг поднимает волну, а она оставляет за собой символы с множителями."),
        chips=[("Released on Stake", "Вышла на Stake"), ("6×5 clusters", "Кластеры 6×5"), ("50,000× max win", "Макс. выигрыш 50 000×"), ("3 bonuses", "3 бонуса")],
        lead=("Hot Queen is a slot about an underwater palace and its mistress. A 6×5 board with clusters and cascades, and one signature mechanic: pearls raise a wave that rolls across the board and turns ordinary cells into multiplied symbols.",
              "Hot Queen — слот о подводном дворце и его хозяйке. Поле 6×5 с кластерами и каскадами и одна фирменная механика: жемчуг поднимает волну, она проходит по полю и превращает обычные клетки в символы с множителями."),
        meta=[(("Role", "Роль"), SOLO), (("Format", "Формат"), ("6×5 cluster pays with cascades", "Кластеры 6×5 с каскадами")), PLATFORMS,
              (("Status", "Статус"), ("Released on Stake, December 2026", "Вышла на Stake в декабре 2026"))],
        stats=[(("", "50", " 000×"), ("Max win, × bet", "Максимальный выигрыш, × ставки")),
               (("96.", "70", "%"), ("RTP in every mode", "RTP в каждом режиме")),
               (("", "7", ""), ("Game modes, bonus purchases included", "Игровых режимов, включая покупку бонусов"))],
        story=[(("Idea", "Идея"),
                ("An ocean slot with a hero the player remembers. The queen is not decoration: she watches the board, raises the wave with her staff and hosts every bonus.",
                 "Морской слот с героиней, которую запоминают. Королева здесь не декорация: она следит за полем, поднимает волну жезлом и ведёт каждый бонус.")),
               (("Mechanic", "Механика"),
                ("When three or more pearls lie on the board and no cluster is left, the wave comes. It turns the pearls and a few more cells into one symbol with ×2 on each, and multipliers inside a cluster add up.",
                 "Когда на поле лежат три жемчужины или больше, а кластеров не осталось, приходит волна. Она превращает жемчуг и ещё несколько клеток в один символ с ×2 на каждом, а множители внутри кластера складываются.")),
               (("My part", "Что сделал я"),
                ("Everything from the first sketch to the release: rules, a math model with frozen outcome tables, the queen and the symbols, layered animation, sound, interface and the PixiJS client.",
                 "Всё от первого наброска до релиза: правила, математическая модель с замороженными таблицами исходов, королева и символы, анимация по слоям, звук, интерфейс и клиент на PixiJS."))],
        blocks=[
            dict(kind="gal", n=3, title=("Pearls raise<br />the wave", "Жемчуг поднимает<br />волну"),
                 lead=("One base game spin in three frames. This is the moment an ordinary spin can turn into a big one.",
                       "Один спин базовой игры в трёх кадрах. Это тот момент, когда рядовой спин может стать крупным."),
                 items=[("wave-1", ("Pearls stay on the board", "Жемчуг остаётся на поле"), ("Three or more, and no cluster left to pay.", "Три или больше, и ни одного кластера.")),
                        ("wave-2", ("The queen calls the wave", "Королева зовёт волну"), ("It crosses the board from left to right.", "Она проходит по полю слева направо.")),
                        ("wave-3", ("The cluster pays", "Кластер платит"), ("The changed cells carry ×2, and the multipliers add up.", "Изменённые клетки несут ×2, и множители складываются."))]),
            dict(kind="gal", n=2, title=("The whole look,<br />redrawn", "Весь стиль —<br />заново"),
                 lead=("The first complete version looked soft and quiet, and symbols blended with the board. Before the release I redrew the queen, the symbols, the frame, the backgrounds and the lettering around one rule: large facets, clean colour, dark outline.",
                       "Первая полная версия выглядела мягко и тихо, символы сливались с полем. Перед релизом я перерисовал королеву, символы, раму, фоны и надписи по одному правилу: крупные грани, чистый цвет, тёмный контур."),
                 items=[("look-old", ("Before", "Было"), ("Siren's Song in the first version.", "«Песнь сирены» в первой версии.")),
                        ("board-siren", ("Released", "В релизе"), ("The same bonus today.", "Тот же бонус сегодня."))]),
            dict(kind="feats", n=3, title=("One heroine,<br />three bonuses", "Одна героиня,<br />три бонуса"),
                 lead=("Face, crown and costume stay the same. Pose, prop and mood change with the bonus.",
                       "Лицо, корона и костюм остаются. Поза, предмет и настроение меняются вместе с бонусом."),
                 items=[("b-treasury", ("Treasury", "Сокровищница"), ("3 scatters", "3 скаттера"),
                         ("Three respins on a 5×3 board. Every chest or collector brings them back, and a collector takes everything in its row and column.", "Три респина на поле 5×3. Каждый сундук или коллектор возвращает их, а коллектор забирает всё в своей строке и столбце.")),
                        ("b-siren", ("Siren's Song", "Песнь сирены"), ("4 scatters", "4 скаттера"),
                         ("10 free spins with a wave on each. The song starts at ×2 and doubles with every pearl, up to ×1024.", "10 фриспинов, в каждом волна. Песня начинается с ×2 и удваивается с каждой жемчужиной, до ×1024.")),
                        ("b-heart", ("Heart of the Ocean", "Сердце океана"), ("5 scatters", "5 скаттеров"),
                         ("8 free spins to collect shells. Every two double the finale multiplier, up to ×1024.", "8 фриспинов на сбор раковин. Каждые две удваивают множитель финала, до ×1024."))]),
            dict(kind="gal", n=3, title=("Each bonus is<br />its own place", "У каждого бонуса<br />своё место"),
                 lead=("New light, new counters, new rules on the same board, so the player always knows where they are.",
                       "Другой свет, другие счётчики, другие правила на том же поле: игрок всегда понимает, где он."),
                 items=[("board-treasury", ("Treasury", "Сокровищница"), ("A collector pulls in the chests of its row and column.", "Коллектор стягивает сундуки своей строки и столбца.")),
                        ("board-heart", ("Heart of the Ocean, the finale", "Финал «Сердца океана»"), ("Shells open one by one. A Tide opens the cells next to it.", "Раковины открываются по одной. Прилив открывает соседние клетки.")),
                        ("board-pearl", ("Black Pearl", "Чёрная жемчужина"), ("A round with a single result: the lower the pearl sinks, the larger the win.", "Раунд с одним результатом: чем ниже опустится жемчужина, тем больше выигрыш."))]),
            dict(kind="gal", n=6, h="380px", keep=True, title=("Finding<br />the queen", "Как нашлась<br />королева"),
                 lead=("I started with a cartoon octopus, then moved to a human hero and kept changing the manner until the character became recognisable, matched the symbols and could be animated.",
                       "Начал с мультяшного осьминога, потом ушёл к человеку и менял манеру, пока персонаж не стал узнаваемым, не совпал с символами и не стал пригоден для анимации."),
                 items=[("h-octopus", ("Octopus explorer", "Осьминог-исследователь"), None), ("h-first", ("The first queen", "Первая королева"), None),
                        ("h-guardian", ("A realistic guardian", "Реалистичная хранительница"), None), ("h-gacha", ("The turn to anime", "Поворот к аниме"), None),
                        ("h-anime", ("The first version of the game", "Первая версия игры"), None, "fit"), ("queen", ("The released queen", "Королева в релизе"), None, "fit")]),
            dict(kind="strip", title=("Symbols", "Символы"),
                 lead=("Nine paying symbols and the pearl. Checked small and without colour, so they read on a phone.",
                       "Девять платящих символов и жемчужина. Проверял в мелком размере и без цвета, чтобы читались на телефоне."),
                 items=["pearl", "s8", "s7", "s6", "s5", "s4", "s3", "s2", "s1", "s0"]),
            dict(kind="duo", title=PHONE_TITLE,
                 points=[(("Layouts", "Раскладки"), ("Desktop, popout window and phone, portrait included.", "Десктоп, popout-окно и телефон, включая портрет.")),
                         (("Controls", "Управление"), ("Turbo, autoplay, bonus menu with a confirmation step.", "Турбо, автоигра, меню бонусов с подтверждением покупки.")),
                         (("Honest client", "Честный клиент"), ("The game replays server outcomes and never calculates a win itself.", "Игра воспроизводит исходы сервера и сама выигрыш не считает."))]),
            dict(kind="gal", n=2, title=("The win<br />grows", "Победа<br />растёт"),
                 lead=("Four levels, and each one adds colour, light and coins to the previous one.", "Четыре уровня, и каждый добавляет к прошлому цвет, свет и монеты."),
                 items=[("win-big", ("Big Win", "Big Win"), None), ("win-mega", ("Mega Win", "Mega Win"), None),
                        ("win-epic", ("Epic Win", "Epic Win"), None), ("win-max", ("Max Win", "Max Win"), ("50,000 × bet.", "50 000 × ставки."))]),
        ],
    ),
    dict(
        slug="gangsta-mob", idx="02", accent="#ffb52e", dark="#4a0f2a", year="2026", title="Gangsta Mob",
        tagline=("Pigeon mafia cluster slot. Concept, math, art, animation and build", "Кластерный слот о голубиной мафии. Концепт, математика, арт, анимация и сборка"),
        card=("A pigeon mafia with a baguette where the cigar should be. The crew flies over a 6×6 board and drops wild splats of up to ×100.",
              "Голубиная мафия с багетом вместо сигары. Банда пролетает над полем 6×6 и роняет дикие кляксы с множителями до ×100."),
        chips=[("Released on Stake", "Вышла на Stake"), ("6×6 clusters", "Кластеры 6×6"), ("50,000× max win", "Макс. выигрыш 50 000×"), ("4 bonuses", "4 бонуса")],
        lead=("Gangsta Mob is a slot about a pigeon boss and his crew. Five or more equal symbols side by side win on a 6×6 board, and the pigeons do what pigeons do: every splat they drop is wild and carries a multiplier.",
              "Gangsta Mob — слот о голубином боссе и его банде. На поле 6×6 платят пять и больше одинаковых символов рядом, а голуби делают то, что делают голуби: каждая клякса работает как вайлд и несёт множитель."),
        meta=[(("Role", "Роль"), SOLO), (("Format", "Формат"), ("6×6 cluster pays with cascades", "Кластеры 6×6 с каскадами")), PLATFORMS,
              (("Status", "Статус"), ("Released on Stake, December 2026", "Вышла на Stake в декабре 2026"))],
        stats=[(("", "50", " 000×"), ("Max win, × bet", "Максимальный выигрыш, × ставки")),
               (("96.", "70", "%"), ("RTP in every mode", "RTP в каждом режиме")),
               (("×", "100", ""), ("Top multiplier of a single splat", "Наибольший множитель одной кляксы"))],
        story=[(("Idea", "Идея"),
                ("Mafia films played by city pigeons. Bread is the money, a bakery is the headquarters, and the Don solves every problem by eating it.",
                 "Мафиозное кино в исполнении городских голубей. Хлеб здесь вместо денег, пекарня вместо штаба, а Дон решает любую проблему тем, что съедает её.")),
               (("Mechanic", "Механика"),
                ("One idea feeds the whole game. A pigeon drops up to three splats from ×2 to ×100, and splats in one group multiply each other. After an empty spin a flock may raid the board, and a raid always wins.",
                 "Вся игра растёт из одной идеи. Голубь роняет до трёх клякс от ×2 до ×100, и кляксы в одной группе перемножаются. После пустого спина на поле может налететь стая, и налёт всегда приносит выигрыш.")),
               (("My part", "Что сделал я"),
                ("Everything: rules, a math model with an independent recount, the Don and his crew, nine symbols, backgrounds, animation in code, music and effects, interface, the client and the launch trailer.",
                 "Всё: правила, математическая модель с независимым пересчётом, Дон и его банда, девять символов, фоны, анимация в коде, музыка и эффекты, интерфейс, клиент и трейлер к запуску."))],
        blocks=[
            dict(kind="gal", n=3, title=("A raid<br />saves the spin", "Налёт<br />спасает спин"),
                 lead=("One base game spin in three frames: nothing, then pigeons, then a win.",
                       "Один спин базовой игры в трёх кадрах: ничего, потом голуби, потом выигрыш."),
                 items=[("raid-1", ("The flock arrives", "Прилетает стая"), ("After an empty spin it may drop 4 to 6 splats at once.", "После пустого спина она может сбросить сразу от 4 до 6 клякс.")),
                        ("raid-2", ("Splats join a group", "Кляксы входят в группу"), ("A splat is wild and works for every group it touches.", "Клякса — это вайлд, она работает на каждую группу рядом.")),
                        ("raid-3", ("Multipliers multiply", "Множители перемножаются"), ("Several splats in one group multiply each other.", "Несколько клякс в одной группе умножают друг друга."))]),
            dict(kind="feats", n=4, title=("Four bonuses,<br />four different games", "Четыре бонуса,<br />четыре разные игры"),
                 lead=("No bonus is a stronger copy of another one. Each has its own rule and its own scene.",
                       "Ни один бонус не повторяет другой в усиленном виде. У каждого своё правило и своя сцена."),
                 items=[("b-don", ("The Don Eats", "The Don Eats"), ("3 bonus pigeons", "3 голубя BONUS"),
                         ("Bread stays on the board. A bell sends the Don to eat a whole column, multiplied by his belly.", "Хлеб остаётся на поле. Звонок зовёт Дона, и он съедает целый столбец с умножением на живот.")),
                        ("b-flock", ("Drop Squad", "Drop Squad"), ("4 bonus pigeons", "4 голубя BONUS"),
                         ("10 free spins. Splats stay to the end, and a second hit doubles them.", "10 фриспинов. Кляксы остаются до конца, повторное попадание удваивает их.")),
                        ("b-giant", ("Big Baby", "Big Baby"), ("5 bonus pigeons", "5 голубей BONUS"),
                         ("A giant wild chick grows with wins, up to ×100. At 6×6 she fills the board for the max win.", "Гигантский дикий птенец растёт от выигрышей, до ×100. На размере 6×6 он занимает всё поле, и это максимальный выигрыш.")),
                        ("b-secret", ("Black Pigeon", "Black Pigeon"), ("3 secret pigeons", "3 голубя SECRET"),
                         ("The hidden one: it cannot be bought directly. A splat in every column from the first spin.", "Скрытый бонус: напрямую его не купить. Клякса в каждом столбце с первого спина."))]),
            dict(kind="gal", n=3, title=("The city<br />after dark", "Город<br />после заката"),
                 lead=("Every mode has its own place, light and way in.", "У каждого режима своё место, свет и вход."),
                 items=[("shot-don", ("The Don's dining room", "Столовая Дона"), ("His neck reaches over the board and he eats from above.", "Шея тянется над полем, и Дон ест сверху.")),
                        ("shot-flock", ("Drop Squad over the roofs", "Drop Squad над крышами"), ("Pilots in leather helmets work above the clouds.", "Лётчики в шлемах работают над облаками.")),
                        ("shot-giant", ("The nest", "Гнездо"), ("Each new size breaks her belt.", "С каждым новым размером лопается ремень.")),
                        ("shot-secret", ("Black Pigeon", "Black Pigeon"), ("The picture glitches, the lights go out and the crew turns black.", "Картинка сбоит, свет гаснет, и банда становится чёрной.")),
                        ("shot-random", ("Random pigeon", "Голубь RANDOM"), ("He opens one of the four bonuses, the hidden one included.", "Открывает один из четырёх бонусов, в том числе скрытый.")),
                        ("shot-egg", ("Golden Egg", "Golden Egg"), ("A round with a single result. The Don breaks the egg and shows what is inside.", "Раунд с одним результатом. Дон разбивает яйцо и показывает, что внутри."))]),
            dict(kind="gal", n=3, title=("From noir<br />to cartoon", "От нуара<br />к мультфильму"),
                 lead=("The first Don wore a pinstripe suit in a dark alley. Next to Hot Queen the whole scene looked grey, so I threw the whole set away and drew it again: flat colour, one shadow, thick outline, one joke per character.",
                       "Первый Дон стоял в тёмном переулке в костюме в полоску. Рядом с Hot Queen вся сцена выглядела серой. Я выбросил весь набор и нарисовал заново: плоский цвет, одна тень, толстый контур, у каждого персонажа одна шутка."),
                 items=[("look-1", ("First frame", "Первый кадр"), ("Dark, detailed, hard to read.", "Темно, подробно, трудно прочитать.")),
                        ("look-2", ("The noir Don", "Дон из нуара"), ("The hero got better, the scene did not.", "Герой стал лучше, сцена нет.")),
                        ("look-3", ("The game", "Игра"), ("New hero, symbols and light.", "Новые герой, символы и свет."))]),
            dict(kind="strip", title=("Nine suspects<br />and three pigeons", "Девять подозреваемых<br />и три голубя"),
                 lead=("A crooked cop with a croissant moustache, an informer with a taped mouth, a toast in a basin of cement. A plain object with no joke did not make it into the set.",
                       "Продажный полицейский с усами-круассаном, доносчик с заклеенным ртом, тост в тазу с цементом. Предмет без шутки в набор не попадал."),
                 items=["s-cat", "s-toast", "s-rat", "s-foot", "s-case", "s-cup", "s-die", "s-cap", "s-knuck", "p-bonus", "p-secret", "p-random"]),
            dict(kind="gal", n=1, title=("Alive,<br />layer by layer", "Живые,<br />слой за слоем"),
                 lead=("Each symbol is cut into parts and moved by code, so blinks, steam and trembling never repeat in step.",
                       "Каждый символ разрезан на части и двигается кодом, поэтому моргание, пар и дрожь не повторяются в такт."),
                 items=[("showcase", ("Symbols: layers, movement, win", "Символы: слои, движение, выигрыш"), ("The whole set as it lives in the game.", "Весь набор так, как он живёт в игре."))]),
            dict(kind="duo", title=PHONE_TITLE,
                 points=[(("Phone first", "Телефон отдельно"), ("The portrait scene is composed separately: the board takes the full width and the Don looks over it.", "Вертикальная сцена собрана отдельно: поле занимает всю ширину, а Дон выглядывает из-за него.")),
                         (("Controls", "Управление"), ("Turbo, autoplay, replay and recovery of an unfinished round.", "Турбо, автоигра, повтор и восстановление незавершённого раунда.")),
                         (("Honest client", "Честный клиент"), ("The game replays server outcomes and never calculates a win itself.", "Игра воспроизводит исходы сервера и сама выигрыш не считает."))]),
            dict(kind="gal", n=3, title=("The win<br />grows", "Победа<br />растёт"),
                 lead=("Wings, baguettes and bread instead of coins. The Don watches the count and reacts to every level.", "Крылья, багеты и хлеб вместо монет. Дон следит за счётом и реагирует на каждый уровень."),
                 items=[("win-big", ("Big Win", "Big Win"), None), ("win-mega", ("Mega Win", "Mega Win"), None), ("win-epic", ("Epic Win", "Epic Win"), None)]),
            dict(kind="gal", n=1, title=("Launch<br />trailer", "Трейлер<br />к запуску"),
                 lead=("Twenty seconds cut to the game's own music. The scenes are filmed from the game itself.", "Двадцать секунд под музыку самой игры. Сцены сняты с самой игры."),
                 items=[("trailer", ("Gangsta Mob, launch trailer", "Gangsta Mob, трейлер"), ("Plays without sound on this page.", "На этой странице идёт без звука."))]),
        ],
    ),
    dict(
        slug="candy-lab", idx="03", accent="#ff5fb0", dark="#2a0a2e", year="2026", title="Candy Lab",
        tagline=("Candy laboratory cluster slot. Art direction, UI/UX, mechanics and math", "Кластерный слот о кондитерской лаборатории. Арт-дирекшен, UI/UX, механика и математика"),
        card=("A candy laboratory with a mad doctor in charge. A 7×7 board where cells remember their wins and charge their multiplier up to ×64.",
              "Кондитерская лаборатория, где хозяйничает безумный доктор. Поле 7×7, где клетки запоминают выигрыши и копят множитель до ×64."),
        chips=[("Pre-release", "Пре-релиз"), ("7×7 clusters", "Кластеры 7×7"), ("10,000× max win", "Макс. выигрыш 10 000×"), ("RTP 96.5%", "RTP 96,5%")],
        lead=("Candy Lab is a 7×7 cluster slot set in a candy laboratory with a mad doctor in charge. The board remembers: every win charges its cells, and a charged cell doubles its multiplier up to ×64.",
              "Candy Lab — кластерный слот 7×7 о кондитерской лаборатории, где хозяйничает безумный доктор. Поле запоминает: каждый выигрыш заряжает клетки, а заряженная клетка удваивает множитель до ×64."),
        meta=[(("Role", "Роль"), ("Owner and art director: style, UI/UX, mechanics. Math and release together with a second developer",
                                  "Владелец и арт-директор: стиль, UI/UX, механика. Математика и релиз вместе со вторым разработчиком")),
              (("Format", "Формат"), ("7×7 cluster pays with cascades", "Кластеры 7×7 с каскадами")), PLATFORMS,
              (("Status", "Статус"), ("Pre-release: math v7, final polish", "Пре-релиз: математика v7, финальная полировка"))],
        stats=[(("", "10", " 000×"), ("Max win, × bet", "Максимальный выигрыш, × ставки")),
               (("96.", "5", "%"), ("RTP in every mode", "RTP в каждом режиме")),
               (("×", "64", ""), ("Top multiplier of a single cell", "Наибольший множитель одной клетки"))],
        story=[(("Idea", "Идея"),
                ("A bright candy game that still feels like a machine: pipes, tanks, gauges and a doctor who fires wilds onto the board when he loses his temper.",
                 "Яркая конфетная игра, которая при этом ощущается как машина: трубы, баки, манометры и доктор, который в припадке стреляет вайлдами по полю.")),
               (("Mechanic", "Механика"),
                ("The first win charges a cell, every next one doubles it: ×2, ×4, ×8 and up to ×64. Charges of a cluster add up. Bombs, mixers and rockets start chain reactions.",
                 "Первый выигрыш заряжает клетку, каждый следующий удваивает её: ×2, ×4, ×8 и до ×64. Заряды кластера складываются. Бомбы, миксеры и ракеты запускают цепные реакции.")),
               (("My part", "Что сделал я"),
                ("The visual style, chosen after several explored worlds, the symbol set, HUD and menus, bonus design and the decisions behind the math: three bonuses, Portal Spin and Crown Formula.",
                 "Визуальный стиль, выбранный после нескольких опробованных миров, набор символов, HUD и меню, дизайн бонусов и решения по математике: три бонуса, Portal Spin и Crown Formula."))],
        blocks=[
            dict(kind="gal", n=2, title=("The game<br />today", "Игра<br />сегодня"),
                 lead=("Frames from the current build.", "Кадры из текущей сборки."),
                 items=[("shot-loading", ("Loading screen", "Экран загрузки"), ("The doctor meets the player and the three cards explain the game.", "Доктор встречает игрока, три карточки объясняют игру.")),
                        ("shot-base", ("Base game", "Базовая игра"), ("7×7 board, tanks on the sides fill up as the round goes.", "Поле 7×7, баки по бокам наполняются по ходу раунда.")),
                        ("shot-menu", ("Bonus menu", "Меню бонусов"), ("Five offers on one screen, each with its price and a plain description.", "Пять предложений на одном экране, у каждого цена и простое описание.")),
                        ("shot-portal-out", ("The shot", "Выстрел"), ("The scatters have landed: the doctor opens a portal under his feet and drops through it.", "Скаттеры собраны: доктор открывает портал у себя под ногами и проваливается в него.")),
                        ("shot-intro", ("Bonus intro", "Вход в бонус"), ("The rules of the bonus before the first spin.", "Правила бонуса перед первым спином.")),
                        ("shot-portal-in", ("Into the bonus", "Попадание в бонус"), ("He falls out of a portal in the ceiling, already in the bonus room.", "Он выпадает из портала в потолке уже в комнате бонуса.")),
                        ("shot-bonus", ("Super Caramel", "Super Caramel"), ("Charges stay on the board and it heats up towards the end.", "Заряды остаются на поле, и к концу оно разогревается.")),
                        ("shot-win", ("Big win", "Крупный выигрыш"), ("The win title in the style of the game.", "Титул победы в стиле игры."))]),
            dict(kind="feats", n=3, title=("Bonuses<br />and features", "Бонусы<br />и фичи"),
                 lead=("One scatter symbol. The number of scatters on the board picks the bonus and paints them in its colour.",
                       "Скаттер один. Число скаттеров на поле выбирает бонус и окрашивает их в его цвет."),
                 items=[("b-vault", ("Sugar Vault", "Sugar Vault"), ("3 scatters", "3 скаттера"),
                         ("Hold-and-win on an empty board. Every new prize resets the spins to 3, the mixer carries prizes to the bank.", "Hold-and-win на пустом поле. Каждый новый приз возвращает 3 спина, миксер уносит призы в банк.")),
                        ("b-super", ("Super Caramel", "Super Caramel"), ("4 scatters", "4 скаттера"),
                         ("10 free spins. Charges stay for the whole bonus, and Doctor's Madness strikes once on a random spin.", "10 фриспинов. Заряды живут весь бонус, а «Безумие доктора» срабатывает один раз на случайном спине.")),
                        ("b-secret", ("Secret Formula", "Secret Formula"), ("5+ scatters", "5+ скаттеров"),
                         ("12 free spins on a board that starts at ×2. The rare bonus that cannot be bought.", "12 фриспинов на поле, которое стартует с ×2. Редкий бонус, который нельзя купить.")),
                        ("b-portal", ("Portal Spin", "Portal Spin"), ("100× bet", "100× ставки"),
                         ("One spin on a ×16 board with a guaranteed rain of wilds.", "Один спин на поле ×16 с гарантированным дождём вайлдов.")),
                        ("s7", ("Crown Formula", "Crown Formula"), ("2000× bet", "2000× ставки"),
                         ("One spin for the max win: six scatters pay 10,000×, anything else pays nothing.", "Один спин за максимальным выигрышем: шесть скаттеров платят 10 000×, всё остальное ничего.")),
                        ("s8", ("Hot Mode", "Hot Mode"), ("About 1 in 500 bonuses", "Примерно 1 на 500 бонусов"),
                         ("Five scatters inside Super Caramel turn it into Secret Formula, and the charges stay.", "Пять скаттеров внутри Super Caramel превращают его в Secret Formula, заряды остаются."))]),
            dict(kind="strip", title=("Symbols", "Символы"),
                 lead=("Seven candies and the specials: bonus, bomb, mixer, rocket and crystal.", "Семь конфет и спецсимволы: бонус, бомба, миксер, ракета и кристалл."),
                 items=[f"s{i}" for i in range(12)]),
            dict(kind="gal", n=2, h="380px", title=("One theme,<br />several worlds", "Одна тема,<br />несколько миров"),
                 lead=("Before choosing a style I tested each one on the full symbol set and on the game screen.",
                       "Прежде чем выбрать стиль, проверял каждый на полном наборе символов и на игровом экране."),
                 items=[("c-dark", ("Dark factory", "Мрачная фабрика"), ("Copper, steam and warm light.", "Медь, пар и тёплый свет.")),
                        ("c-land", ("Soft 3D candy land", "Мягкая 3D-страна сладостей"), ("Built in Blender.", "Собрана в Blender.")),
                        ("c-specials", ("Painterly specials", "Живописные спецсимволы"), ("Flask, bomb, mixer and rocket.", "Колба, бомба, миксер и ракета."), "fit"),
                        ("c-3d", ("12 symbols in 3D", "12 символов в 3D"), ("One camera and one light for the whole set.", "Одна камера и один свет на весь набор."), "fit")]),
            dict(kind="gal", n=3, h="300px", title=("3D keeps the form,<br />AI adds the paint", "3D держит форму,<br />ИИ добавляет живопись"),
                 lead=("The render sets silhouette and light, the depth map helps the image model keep them. Symbols stay precise and still get a hand-made surface.",
                       "Рендер задаёт силуэт и свет, карта глубины помогает нейросети их не потерять. Символы остаются точными и получают ручную фактуру."),
                 items=[("p-beauty", ("Blender render", "Рендер из Blender"), None, "fit"), ("p-depth", ("Depth map for ComfyUI", "Карта глубины для ComfyUI"), None, "fit"),
                        ("p-paint", ("Paint-over in Gemini", "Прорисовка в Gemini"), None, "fit")]),
            dict(kind="duo", title=PHONE_TITLE,
                 points=[(("Layouts", "Раскладки"), ("Desktop, popout window and phone. In portrait the doctor moves above the board.", "Десктоп, popout-окно и телефон. В портрете доктор переезжает наверх, над полем.")),
                         (("Controls", "Управление"), ("Turbo, autoplay with stop conditions, bonus menu with a confirmation step.", "Турбо, автоигра с условиями остановки, меню бонусов с подтверждением покупки.")),
                         (("Honest client", "Честный клиент"), ("In a live session the server supplies outcomes, prices and balance. The client only plays them back.", "В живой сессии исходы, цены и баланс даёт сервер. Клиент их только воспроизводит."))]),
            dict(kind="wins", title=("The win<br />grows", "Победа<br />растёт"),
                 lead=("Big, Mega and Epic Win in candy lettering.", "Big, Mega и Epic Win конфетными буквами."),
                 items=[("win-big", "Big Win", "44%"), ("win-mega", "Mega Win", "66%"), ("win-epic", "Epic Win", "88%")]),
        ],
    ),
    dict(
        slug="midnight-mail", idx="04", accent="#ff7a5c", dark="#1c1029", year="2026", title="Midnight Mail",
        tagline=("Winter post office cluster slot. Concept, math, art, animation and build", "Кластерный слот о зимней почте. Концепт, математика, арт, анимация и сборка"),
        card=("A snowy night at the post office. After the cascades a second game begins: marked cells are sorted into coins, multipliers and collector bags.",
              "Снежная ночь на почте. После каскадов начинается вторая игра: отмеченные клетки сортируются в монеты, множители и мешки-коллекторы."),
        chips=[("Release build", "Релизная сборка"), ("6×5 clusters", "Кластеры 6×5"), ("50,000× max win", "Макс. выигрыш 50 000×"), ("15 modes", "15 режимов")],
        lead=("Midnight Mail is a 6×5 cluster slot set in a snowy night post office. After the cascades a second game begins: every cell that won is stamped, and the stamped cells are sorted into coins, multipliers and collector bags.",
              "Midnight Mail — кластерный слот 6×5 о ночной заснеженной почте. После каскадов начинается вторая игра: каждая сыгравшая клетка получает штемпель, и отмеченные клетки сортируются в монеты, множители и мешки-коллекторы."),
        meta=[(("Role", "Роль"), SOLO), (("Format", "Формат"), ("6×5 cluster pays, cascades and sorting", "Кластеры 6×5, каскады и сортировка")), PLATFORMS,
              (("Status", "Статус"), ("Release build for Stake Engine", "Релизная сборка для Stake Engine"))],
        stats=[(("", "50", " 000×"), ("Max win, × bet", "Максимальный выигрыш, × ставки")),
               (("96.", "35", "%"), ("RTP in all 15 modes", "RTP во всех 15 режимах")),
               (("", "15", ""), ("Modes: 5 game types at 3 volatility levels", "Режимов: 5 типов игры на 3 уровнях волатильности"))],
        story=[(("Idea", "Идея"),
                ("A New Year game with the warmth of a hand-drawn cartoon: thick outline, snow and lantern light that tie symbols, board and background into one picture.",
                 "Новогодняя игра с теплом рисованного мультфильма: плотный контур, снег и свет фонарей собирают символы, поле и фон в одну картинку.")),
               (("Mechanic", "Механика"),
                ("Winning cells stay marked. After the last cascade they are sorted into money from 0.2× to 500×, holly multipliers from ×2 to ×20 and bags that collect all money on the board.",
                 "Сыгравшие клетки остаются отмеченными. После последнего каскада они сортируются в монеты от 0,2× до 500×, остролист с множителями от ×2 до ×20 и мешки, которые собирают все монеты с поля.")),
               (("My part", "Что сделал я"),
                ("Rules, three volatility levels for every game type, 15 outcome tables with an independent recount, all art and animation, the client with replay and social mode, and the release package.",
                 "Правила, три уровня волатильности для каждого типа игры, 15 таблиц исходов с независимым пересчётом, весь арт и анимация, клиент с повтором раунда и social-режимом и релизный пакет."))],
        blocks=[
            dict(kind="feats", n=4, title=("The stamp turns<br />cells into prizes", "Штемпель превращает<br />клетки в призы"),
                 lead=("Sorting is a second game inside the spin. A cell can become a bag only once per sorting, so every chain ends.",
                       "Сортировка — вторая игра внутри спина. Клетка может стать мешком только раз за сортировку, поэтому любая цепочка заканчивается."),
                 items=[("sp-coin", ("Coins", "Монеты"), ("Money", "Деньги"), ("From 0.2× to 500× the bet.", "От 0,2× до 500× ставки.")),
                        ("sp-holly", ("Holly", "Остролист"), ("Multiplier", "Множитель"), ("Multiplies the prizes around it, from ×2 to ×20.", "Умножает призы вокруг себя, от ×2 до ×20.")),
                        ("sp-bag", ("Bag", "Мешок"), ("Collector", "Коллектор"), ("Collects all coins, then the cells reveal again.", "Собирает все монеты, после чего клетки открываются заново.")),
                        ("sp-horn", ("Post horn", "Почтовый рожок"), ("Booster", "Усилитель"), ("Adds a fixed amount to every coin of the first reveal.", "Добавляет прибавку к каждой монете первого открытия."))]),
            dict(kind="gal", n=2, title=("The bonus<br />at work", "Бонус<br />в деле"),
                 lead=("The screen that opens a delivery and the sorting that follows on the board.", "Экран, с которого начинается доставка, и сортировка на поле после него."),
                 items=[("entry", ("Bonus start", "Начало бонуса"), ("The name of the delivery, the number of free spins and its rule.", "Название доставки, число фриспинов и её правило.")),
                        ("board", ("Sorting", "Сортировка"), ("Marked cells open into coins, and the bags collect them.", "Отмеченные клетки открываются монетами, а мешки их собирают."))]),
            dict(kind="feats", n=3, title=("Three<br />deliveries", "Три<br />доставки"),
                 lead=("Each bonus gives 10 free spins. A stronger one can start from a weaker one: spins, marked cells and the total carry over.",
                       "Каждый бонус даёт 10 фриспинов. Более сильный может вырасти из слабого: спины, отмеченные клетки и сумма переносятся."),
                 items=[("t-night", ("Night Delivery", "Night Delivery"), ("3 FS symbols", "3 символа FS"),
                         ("Marked cells that stay empty remain marked for the next spin.", "Отмеченные клетки, которые остались пустыми, переходят на следующий спин.")),
                        ("t-express", ("Express Delivery", "Express Delivery"), ("4 FS symbols", "4 символа FS"),
                         ("The same, and every post horn raises a boost that lasts until the bonus ends.", "То же, и каждый рожок поднимает прибавку, которая держится до конца бонуса.")),
                        ("t-midnight", ("Midnight Delivery", "Midnight Delivery"), ("5 FS symbols", "5 символов FS"),
                         ("The same, and a post horn arrives with every sorting.", "То же, и рожок приходит на каждую сортировку."))]),
            dict(kind="points", title=("Fifteen modes,<br />one RTP", "Пятнадцать режимов,<br />один RTP"),
                 lead=("Five game types, each at Low, Normal and High volatility. The player chooses the temperament, the return stays the same.",
                       "Пять типов игры, каждый в Low, Normal и High волатильности. Игрок выбирает темперамент, возврат остаётся тем же."),
                 points=[(("Base game", "Базовая игра"), ("1× the bet.", "1× ставки.")),
                         (("Bonus Hunt", "Bonus Hunt"), ("3× the bet, every bonus exactly 5 times more likely.", "3× ставки, каждый бонус ровно в 5 раз вероятнее.")),
                         (("Night · Express · Midnight", "Night · Express · Midnight"), ("Bonus starts for 100×, 200× and 500× the bet.", "Запуск бонусов за 100×, 200× и 500× ставки.")),
                         (("Checks", "Проверки"), ("Independent recount of every table row with 0 errors. 47 of 47 automated client checks passed.", "Независимый пересчёт каждой строки таблиц, 0 ошибок. Пройдено 47 из 47 автоматических проверок клиента.")),
                         (("Screens", "Экраны"), ("Desktop, Laptop, Popout S and L, Mobile S, M and L, with 10-digit balances.", "Desktop, Laptop, Popout S и L, Mobile S, M и L, включая баланс из 10 цифр."))]),
            dict(kind="duo", title=PHONE_TITLE,
                 points=[(("Controls", "Управление"), ("Turbo, autoplay with stop conditions, slam stop on Spin or Space.", "Турбо, автоигра с условиями остановки, мгновенная остановка по Spin или пробелу.")),
                         (("Recovery", "Восстановление"), ("Replay mode and restore of an unfinished round.", "Режим повтора и восстановление незавершённого раунда.")),
                         (("Social mode", "Social-режим"), ("Restricted wording is replaced and amounts are shown in GC and SC.", "Запрещённые формулировки заменяются, суммы показываются в GC и SC."))]),
        ],
    ),
]


BACK_HOME = ("← Home", "← На главную")
NEXT = ("(Next section)", "(Следующий раздел)")


def T(pair, lang):
    return pair[0] if lang == "en" else pair[1]


def size(slug, name):
    return Image.open(ROOT / "assets" / "slots" / slug / name).size


def ver(slug, name):
    """Content hash for the URL: a replaced picture or video is never served from an old cache."""
    return f"{name}?v=" + hashlib.md5((ROOT / "assets" / "slots" / slug / name).read_bytes()).hexdigest()[:8]


def img(slug, name, alt, up, cls=""):
    w, h = size(slug, f"{name}.webp")
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{up}assets/slots/{slug}/{ver(slug, name + ".webp")}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{e(alt)}" />'


def video(slug, name, label, up, preload="none"):
    w, h = size(slug, f"{name}.jpg")
    base = f"{up}assets/slots/{slug}/"
    mp4, jpg = ver(slug, f"{name}.mp4"), ver(slug, f"{name}.jpg")
    return (f'<video src="{base}{mp4}" poster="{base}{jpg}" width="{w}" height="{h}" muted loop playsinline '
            f'preload="{preload}" data-autoplay aria-label="{e(label)}"></video>')


def media(slug, name, alt, up):
    """A gallery picture, or a silent looping video when <name>.mp4 exists."""
    return video(slug, name, alt, up) if (ROOT / "assets" / "slots" / slug / f"{name}.mp4").exists() else img(slug, name, alt, up)


def lines(title):
    """One masked line per word, so long titles stack instead of overflowing."""
    return "".join(f'<span class="line"><span class="split">{e(w)}</span></span>' for w in title.split())


def head(lang, path, title, desc, image, up, kind, hub=(HUB["title"], "slots.html"), genre="Slot game"):
    url, en_url, ru_url = f"{SITE}/{'ru/' if lang == 'ru' else ''}{path}", f"{SITE}/{path}", f"{SITE}/ru/{path}"
    w, h = Image.open(ROOT / image).size
    home = f"{SITE}/ru/" if lang == "ru" else f"{SITE}/"
    crumbs = [("Mikita Yurkevich", home), (T(hub[0], lang), f"{home}{hub[1]}")] + ([(title.split(" — ")[0], url)] if path != hub[1] else [])
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": kind, "@id": url + "#work", "name": title.split(" — ")[0], "headline": title, "description": desc, "url": url,
         "image": f"{SITE}/{image}", "inLanguage": lang, "genre": genre,
         "author": {"@type": "Person", "@id": f"{SITE}/#person", "name": "Mikita Yurkevich", "url": f"{SITE}/"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}]}
    return f"""  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}" />
  <link rel="canonical" href="{url}" />
  <link rel="alternate" hreflang="en" href="{en_url}" />
  <link rel="alternate" hreflang="ru" href="{ru_url}" />
  <link rel="alternate" hreflang="x-default" href="{en_url}" />
  <meta name="author" content="Mikita Yurkevich" />
  <meta name="robots" content="index, follow, max-image-preview:large" />
  <meta name="theme-color" content="#0a0a0b" />
  <link rel="icon" href="{up}favicon.ico" sizes="any" />
  <link rel="icon" href="{up}favicon.svg" type="image/svg+xml" />
  <link rel="apple-touch-icon" href="{up}apple-touch-icon.png" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="Mikita Yurkevich" />
  <meta property="og:title" content="{e(title)}" />
  <meta property="og:description" content="{e(desc)}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{SITE}/{image}" />
  <meta property="og:image:width" content="{w}" />
  <meta property="og:image:height" content="{h}" />
  <meta property="og:locale" content="{'ru_RU' if lang == 'ru' else 'en_US'}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{e(title)}" />
  <meta name="twitter:description" content="{e(desc)}" />
  <meta name="twitter:image" content="{SITE}/{image}" />
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
  <script>document.documentElement.classList.add('js')</script>
  <link rel="preload" href="{up}assets/fonts/unbounded-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="stylesheet" href="{up}fonts.css?v={V}" />
  <link rel="stylesheet" href="{up}styles.css?v={V}" />
  <link rel="stylesheet" href="{up}slots.css?v={V}" />"""


def nav(lang, path):
    ui = UI[lang]
    links = "\n".join(
        f'      <a href="{h}"{" aria-current=\"page\"" if h == path else ""} data-transition>{e(l)}</a>' for h, l in ui["nav"])
    en_href, ru_href = (path, f"ru/{path}") if lang == "en" else (f"../{path}", path)
    en_cur, ru_cur = ('aria-current="page"', "") if lang == "en" else ("", 'aria-current="page"')
    return f"""  <div class="curtain" aria-hidden="true"></div>
  <div class="cursor" aria-hidden="true"><span class="cursor__label"></span></div>

  <header class="nav">
    <div class="nav__left">
      <a href="index.html" class="nav__logo" data-transition data-magnetic>MY<sup>®</sup></a>
      <span class="nav__status">{e(ui["status"])}<i aria-hidden="true"></i></span>
    </div>
    <nav class="nav__links" aria-label="Main">
{links}
      <a href="#contact">{e(ui["contact"])}</a>
    </nav>
    <div class="nav__right">
      <a class="nav__cv" href="{CV}" target="_blank" rel="noopener">{e(ui["cv"])}</a>
      <div class="nav__lang" aria-label="Language"><a href="{en_href}" hreflang="en" lang="en" {en_cur} data-transition>EN</a><a href="{ru_href}" hreflang="ru" lang="ru" {ru_cur} data-transition>RU</a></div>
    </div>
  </header>"""


def footer(lang, up, label=None):
    ui = UI[lang]
    return f"""  <footer class="contact" id="contact">
    <p class="intro__label">{e(label or ui["contact_label"])}</p>
    <h2 class="contact__title"><span class="line"><span class="split">{e(ui["talk"][0])}</span></span><span class="line"><span class="split">{e(ui["talk"][1])}</span></span></h2>
    <div class="contact__cta">
      <a class="contact__btn" href="mailto:mikitauiux@gmail.com" data-magnetic><small>{e(ui["mail"])}</small><span>mikitauiux@gmail.com</span></a>
      <a class="contact__btn" href="https://t.me/Burysta" target="_blank" rel="noopener" data-magnetic><small>Telegram</small><span>@Burysta ↗</span></a>
    </div>
    <div class="contact__bottom">
      <ul class="contact__links">
        <li><a href="https://www.linkedin.com/in/mikitauiux" target="_blank" rel="noopener">LinkedIn ↗</a></li>
        <li><a href="https://www.behance.net/mikitayurkevich" target="_blank" rel="noopener">Behance ↗</a></li>
        <li><a href="{CV}" target="_blank" rel="noopener">{e(ui["cv"])}</a></li>
      </ul>
      <p>{e(ui["city"])} · <span class="clock">--:--</span></p>
      <p>© 2026 Mikita Yurkevich</p>
    </div>
  </footer>

  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
  <script src="https://unpkg.com/lenis@1.1.13/dist/lenis.min.js"></script>
  <script src="{up}main.js?v={V}"></script>
</body>
</html>
"""


def stats(items, lang):
    return "\n".join(
        f'        <div class="stat"><p class="stat__num" data-prefix="{p}" data-to="{n}" data-suffix="{s}">{p}{n}{s}</p>'
        f'<p class="stat__label">{e(T(label, lang))}</p></div>' for (p, n, s), label in items)


def sec_head(idx, block, lang, name):
    """Head of a slide, the same as on the case pages: "01 / Name", title, lead."""
    lead = f'\n      <p class="sl-sec__lead">{e(T(block["lead"], lang))}</p>' if block.get("lead") else ""
    return (f'      <p class="sl-sec__idx">{idx:02d}<i>/</i>{e(name)}</p>\n'
            f'      <h2 class="sl-sec__title">{T(block["title"], lang).replace("<br />", " ")}</h2>{lead}')


def next_link(href, label, title, tagline, cursor):
    return f'''    <section class="cs-next">
      <a href="{href}" class="cs-next__link" data-transition data-cursor="{e(cursor)}">
        <p class="intro__label">{e(label)}</p>
        <h2 class="cs-next__title">{lines(title)}</h2>
        <p class="cs-next__tagline">{e(tagline)} →</p>
      </a>
    </section>'''


def block_html(slot, block, idx, lang, up):
    slug, kind, ui = slot["slug"], block["kind"], UI[lang]
    out = ['    <section class="sl-sec">', sec_head(idx, block, lang, slot["title"])]
    if kind == "feats":
        out.append(f'      <ul class="sl-grid" style="--n:{block["n"]}">')
        for name, title, tag, text in block["items"]:
            out.append(f'        <li class="sl-feat"><div class="sl-feat__art">{img(slug, name, "", up)}</div>'
                       f'<h3>{e(T(title, lang))}</h3><p>{e(T(text, lang))}</p><small>{e(T(tag, lang))}</small></li>')
        out.append("      </ul>")
    elif kind == "gal":
        style = f'--n:{block["n"]}' + (f';--h:{block["h"]}' if block.get("h") else "")
        out.append(f'      <div class="sl-gal{" sl-gal--keep" if block.get("keep") else ""}" style="{style}">')
        for name, title, text, *fit in block["items"]:
            alt = T(title, lang) + (". " + T(text, lang) if text else "")
            cap = f'<b>{e(T(title, lang))}</b>' + (e(T(text, lang)) if text else "")
            out.append(f'        <figure class="sl-fig{" sl-fig--fit" if fit else ""}"><div class="sl-fig__frame">{media(slug, name, alt, up)}</div>'
                       f'<figcaption>{cap}</figcaption></figure>')
        out.append("      </div>")
    elif kind == "strip":
        out.append('      <ul class="sl-strip">')
        out += [f'        <li>{img(slug, name, "", up)}</li>' for name in block["items"]]
        out.append("      </ul>")
    elif kind == "wins":
        out.append('      <div class="sl-wins">')
        out += [f'        {img(slug, name, alt, up).replace("<img", f"<img style=\"width:{w}\"")}' for name, alt, w in block["items"]]
        out.append("      </div>")
    if kind in ("duo", "points"):
        rows = "\n".join(f'          <li><b>{e(T(k, lang))}</b><span>{e(T(v, lang))}</span></li>' for k, v in block["points"])
        points = f'        <ul class="sl-points">\n{rows}\n        </ul>'
        if kind == "duo":
            out.append('      <div class="sl-duo">\n' + points + "\n"
                       f'        <div class="sl-phone">{video(slug, "phone", f"{slot["title"]} — {ui["phone"]}", up)}</div>\n      </div>')
        else:
            out.append(points)
    out.append("    </section>")
    return "\n".join(out)


def slot_page(slot, nxt, lang):
    ui, up, slug = UI[lang], "../" if lang == "ru" else "", slot["slug"]
    title = f'{slot["title"]} — {T(slot["tagline"], lang)} | Mikita Yurkevich'
    meta = "\n".join(f'        <div data-fade><dt>{e(T(k, lang))}</dt><dd>{e(T(v, lang))}</dd></div>' for k, v in slot["meta"])
    story = "\n".join(f'        <div class="cs-story__item" data-fade><h2 class="cs-story__label">{e(T(h, lang))}</h2><p>{e(T(x, lang))}</p></div>'
                      for h, x in slot["story"])
    blocks = "\n\n".join(block_html(slot, b, i + 1, lang, up) for i, b in enumerate(slot["blocks"]))
    return f'''<!doctype html>
<!-- Generated by scripts/build_slots.py — edit texts there, not here. -->
<html lang="{lang}">
<head>
{head(lang, f"{slug}.html", title, T(slot["card"], lang), f"assets/slots/{slug}/desk.jpg", up, "CreativeWork")}
</head>
<body class="cs-page sl-page" style="--cs:{slot["accent"]};--c2:{slot["dark"]}">
{nav(lang, f"{slug}.html")}

  <main>
    <section class="cs-hero">
      <a href="slots.html" class="cs-back" data-transition data-fade>{e(ui["back"])}</a>
      <div class="cs-hero__top" data-fade><span>({e(ui["slot"])} {slot["idx"]})</span><span>{slot["year"]}</span></div>
      <h1 class="cs-hero__title">{lines(slot["title"])}</h1>
      <p class="cs-hero__tagline" data-fade>{e(T(slot["tagline"], lang))}</p>
      <p class="cs-hero__lead" data-fade>{e(T(slot["lead"], lang))}</p>
      <dl class="cs-meta">
{meta}
      </dl>
      <div class="stats">
{stats(slot["stats"], lang)}
      </div>
    </section>

    <section class="cs-cover sl-cover">
      <div class="cs-cover__frame">
        {video(slug, "desk", f"{slot['title']} — {ui['gameplay']}", up, "metadata")}
      </div>
    </section>

    <section class="cs-story">
{story}
    </section>

    <div class="sl-slides">
{blocks}
    </div>

    <p class="sl-note">{e(ui["note"])}</p>

{next_link(f'{nxt["slug"]}.html', ui["next"], nxt["title"], T(nxt["tagline"], lang), ui["cursor_next"])}
  </main>

{footer(lang, up)}'''


def hub_page(lang):
    ui, up = UI[lang], "../" if lang == "ru" else ""
    name = T(HUB["title"], lang)
    title = f'{name} — {", ".join(s["title"] for s in SLOTS)} | Mikita Yurkevich'
    cards = []
    for s in SLOTS:
        slug = s["slug"]
        chips = " · ".join(e(T(c, lang)) for c in s["chips"])
        cards.append(f'''      <article class="sl-card" style="--c1:{s["accent"]};--c2:{s["dark"]}">
        <a class="sl-card__media case__link" href="{slug}.html" data-transition data-cursor="{e(ui["open"])}" aria-label="{e(s["title"])}">
          <div class="case__media"><div class="case__parallax stage">{video(slug, "desk", f"{s['title']} — {ui['gameplay']}", up, "metadata")}</div></div>
        </a>
        <div class="sl-card__body">
          <span class="sl-card__num">{s["idx"]} · {s["year"]}</span>
          <h2 class="sl-card__title"><a href="{slug}.html" data-transition>{e(s["title"])}</a></h2>
          <p class="sl-card__text">{e(T(s["card"], lang))}</p>
          <p class="sl-card__facts">{chips}</p>
          <a class="btn btn--ghost" data-magnetic href="{slug}.html" data-transition>{e(ui["open_case"])}</a>
        </div>
      </article>''')
    steps = "\n".join(f'        <li class="cap"><span class="cap__n">{i + 1:02d}</span><h3>{e(T(h, lang))}</h3><p>{e(T(p, lang))}</p></li>'
                      for i, (h, p) in enumerate(HUB["steps"]))
    tools = "".join(f"<li>{e(t)}</li>" for t in HUB["tools"])
    return f'''<!doctype html>
<!-- Generated by scripts/build_slots.py — edit texts there, not here. -->
<html lang="{lang}">
<head>
{head(lang, "slots.html", title, T(HUB["desc"], lang), "assets/slots/hot-queen/desk.jpg", up, "CollectionPage")}
</head>
<body class="cs-page sl-page" style="--cs:var(--accent)">
{nav(lang, "slots.html")}

  <main>
    <section class="cs-hero">
      <a href="index.html" class="cs-back" data-transition data-fade>{e(T(BACK_HOME, lang))}</a>
      <div class="cs-hero__top" data-fade><span>{e(T(HUB["eyebrow"], lang))}</span><span>2026</span></div>
      <h1 class="cs-hero__title">{lines(name)}</h1>
      <p class="cs-hero__lead sl-hero__lead" data-fade>{e(T(HUB["lead"], lang))}</p>
      <div class="stats">
{stats(HUB["stats"], lang)}
      </div>
    </section>

    <section class="sl-list">
{chr(10).join(cards)}
    </section>

    <section class="caps">
      <div class="section-head">
        <p class="section-head__idx">(04)</p>
        <h2 class="section-head__title">{T(HUB["steps_title"], lang)}</h2>
      </div>
      <ul class="caps__list">
{steps}
      </ul>
      <div class="tools">
        <p class="intro__label">{e(T(HUB["how_label"], lang))}</p>
        <p class="sl-how">{e(T(HUB["how"], lang))}</p>
        <p class="intro__label">{e(T(HUB["tools_label"], lang))}</p>
        <ul>{tools}</ul>
      </div>
    </section>

    <p class="sl-note">{e(ui["note"])}</p>

{next_link("marketing.html", T(NEXT, lang), T(("Marketing", "Маркетинг"), lang), T(("Banners, social posts, emails and a brandbook", "Баннеры, посты, письма и брендбук"), lang), ui["cursor_next"])}
  </main>

{footer(lang, up)}'''


if __name__ == "__main__":
    for lang in ("en", "ru"):
        out = ROOT if lang == "en" else ROOT / "ru"
        (out / "slots.html").write_text(hub_page(lang), encoding="utf-8")
        for i, s in enumerate(SLOTS):
            (out / f'{s["slug"]}.html').write_text(slot_page(s, SLOTS[(i + 1) % len(SLOTS)], lang), encoding="utf-8")
        print("wrote", lang, "slots.html +", ", ".join(s["slug"] for s in SLOTS))
