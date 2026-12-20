"""Builds marketing.html in English (site root) and Russian (/ru/).
Edit the texts below, then run from the repo root:
    python scripts/build_marketing.py
Pictures are in assets/marketing/. The page frame comes from build_slots.py. Needs Pillow.
Every text is a pair (English, Russian).
"""
import hashlib
from PIL import Image
from build_slots import BACK_HOME, HUB, NEXT, ROOT, T, UI, e, footer, head, lines, nav, next_link, sec_head, stats

TITLE = ("Marketing", "Маркетинг")
DESC = ("Marketing design by Mikita Yurkevich for bookmaker.XYZ and Caswino: key visuals, banners, social posts, emails and a brandbook.",
        "Маркетинговый дизайн Микиты Юркевича для bookmaker.XYZ и Caswino: ключевые образы, баннеры, посты, письма и брендбук.")
EYEBROW = ("(Marketing) — banners, social posts, emails, brandbook", "(Маркетинг) — баннеры, посты, письма, брендбук")
LEAD = ("Campaign graphics for two gambling products. Each one has its own character, and every offer is carried through all the places where a player meets it.",
        "Графика для кампаний двух игровых продуктов. У каждого свой персонаж, и каждое предложение проведено через все места, где его видит игрок.")
STATS = [(("", "2", ""), ("Brands: bookmaker.XYZ and Caswino", "Бренда: bookmaker.XYZ и Caswino")),
         (("", "29", ""), ("Pages in the bookmaker.XYZ brandbook", "Страниц в брендбуке bookmaker.XYZ")),
         (("", "7", ""), ("Ad sizes of one Caswino welcome offer", "Рекламных размеров одного приветственного предложения Caswino"))]
META = [(("Role", "Роль"), ("Marketing and brand design", "Маркетинговый и бренд-дизайн")),
        (("Brands", "Бренды"), ("bookmaker.XYZ · Caswino", "bookmaker.XYZ · Caswino")),
        (("Formats", "Форматы"), ("Banners, social posts, emails, brandbook", "Баннеры, посты, письма, брендбук")),
        (("Industry", "Сфера"), ("iGaming · Casino and sportsbook", "iGaming · Казино и ставки"))]
CONTACT = ("(Contact) — Need a campaign or a brandbook?", "(Контакты) — Нужна кампания или брендбук?")
NOTE = ("Bonus amounts and prize pools on the banners belong to the campaigns they were made for and are not current offers. For an 18+ audience.",
        "Суммы бонусов и призовые фонды на баннерах относятся к кампаниям, для которых они сделаны, и не являются действующими предложениями. Для аудитории 18+.")

XYZ, CAS = ("bookmaker.XYZ", "#b7a6ff", "#0a0812"), ("Caswino", "#ffc700", "#11121d")  # name, accent, slide background

# A row is a list of (picture, caption) or (picture, caption, aspect ratio to crop to).
# A string pair between rows is a label. "pair" rows stay two in a line on phones.
SECTIONS = [
    dict(id="welcome", brand=XYZ, title=("Welcome<br />package", "Пакет<br />новичка"),
         lead=("Anonymous-Alpha, the hooded mascot, is the face of the brand. One picture of him works as a site banner, an email and a pop-up.",
               "Anonymous-Alpha, маскот в капюшоне, — лицо бренда. Один его образ работает как баннер на сайте, письмо и всплывающее окно."),
         rows=[[("hood", ("Key visual", "Ключевой образ")), ("welcome-email", ("Email", "Письмо")), ("welcome-telegram", ("Telegram pop-up", "Окно в Telegram"))],
               [("welcome-desktop", ("Site banner, desktop", "Баннер на сайте, десктоп")), ("welcome-mobile", ("Site banner, phone", "Баннер на сайте, телефон"))]]),
    dict(id="polygon", brand=XYZ, title=("Polygon<br />tournament", "Турнир<br />Polygon"),
         lead=("A joint betting tournament. Prizes first: the cup, the podium and the sums read before anything else.",
               "Совместный турнир по ставкам. Сначала призы: кубок, пьедестал и суммы читаются раньше всего остального."),
         rows=[[("polygon-post", ("Telegram post", "Пост в Telegram")), ("polygon-podium", ("Prize places", "Призовые места"))],
               [("polygon-wide", ("Announcement", "Анонс")), ("polygon-desktop", ("Site banner", "Баннер на сайте"))]]),
    dict(id="launches", brand=XYZ, title=("Launches<br />and draws", "Запуски<br />и розыгрыши"),
         lead=("Social login in a light and a dark theme, and a ticket draw for football fans.",
               "Вход через соцсети в светлой и тёмной теме и розыгрыш билетов для футбольных болельщиков."),
         rows=[[("onchain-light", ("Social login, light theme", "Вход через соцсети, светлая тема"))],
               [("onchain-dark", ("Social login, dark theme", "Вход через соцсети, тёмная тема"))],
               [("lottery", ("Champions League lottery", "Лотерея к Лиге чемпионов"))]]),
    dict(id="brandbook", brand=XYZ, title=("Brandbook", "Брендбук"),
         lead=("29 pages that keep the brand the same in every hand: logo, color, type, grids, banner templates, merch and the mascot.",
               "29 страниц, с которыми бренд одинаков в любых руках: логотип, цвет, шрифт, сетки, шаблоны баннеров, мерч и маскот."),
         rows=[[("bb-cover", ("Cover", "Обложка")), ("bb-mascot", ("Mascot", "Маскот"))],
               [("bb-space", ("Logo clear space", "Охранное поле логотипа")), ("bb-colors", ("Color", "Цвет")), ("bb-type", ("Type", "Шрифт"))],
               [("bb-banners", ("Banner templates", "Шаблоны баннеров")), ("bb-merch", ("Merch", "Мерч"))]]),
    dict(id="ads", brand=CAS, title=("Welcome<br />offer", "Стартовый<br />бонус"),
         lead=("The genie hands over four bonuses. The same message is laid out again for every ad size, from a wide post to a narrow column.",
               "Джинн вручает четыре бонуса. Одно сообщение заново свёрстано под каждый рекламный размер, от широкого поста до узкой колонки."),
         rows=[[("wheel", ("Promo page banner", "Баннер на странице промо"))],
               [("ad-wide", ("1200 × 627", "1200 × 627")), ("ad-square", ("900 × 900", "900 × 900")), ("ad-chest", ("420 × 770", "420 × 770"))]]),
    dict(id="cards", brand=CAS, title=("Deposit<br />bonuses", "Бонусы<br />на депозит"),
         lead=("Four deposits, four cards. I redrew the blue set in two new palettes, so each bonus gets its own scene and the cards stop blending together.",
               "Четыре депозита, четыре карточки. Синий набор я переделал в двух новых палитрах: у каждого бонуса своя сцена, и карточки больше не сливаются."),
         rows=[("Before", "До")] + [[(f"card-now-{i}", None) for i in range(1, 5)]]
              + [("After: gold", "После: золото")] + [[(f"card-gold-{i}", None) for i in range(1, 5)]]
              + [("After: purple and green", "После: фиолетовый и зелёный")] + [[(f"card-green-{i}", None) for i in range(1, 5)]]
              + [("Pop-up banners", "Баннеры всплывающих окон")] + [[("pop-1", None), ("pop-2", None)], [("pop-3", None), ("pop-4", None)]],
         pair=("card",)),
    dict(id="emails", brand=CAS, title=("Emails", "Письма"),
         lead=("Promo letters and service letters share one world: the genie and the fortune teller bring good news and bad news alike.",
               "Промописьма и сервисные письма живут в одном мире: джинн и гадалка приносят и хорошие новости, и плохие."),
         rows=[[("email-welcome", ("Welcome package", "Приветственный пакет"), 600 / 1240), ("email-highroller", ("High roller", "Хайроллер"), 600 / 1240),
                ("email-rollover", ("Rollover rebate", "Возврат с оборота"), 600 / 1240)],
               [("st-deposit", ("Deposit received", "Депозит зачислен")), ("st-crypto", ("Crypto deposit", "Криптодепозит")),
                ("st-withdraw", ("Withdrawal approved", "Вывод одобрен")), ("st-verified", ("Account verified", "Аккаунт подтверждён"))],
               [("st-notverified", ("Account not verified", "Аккаунт не подтверждён")), ("st-locked", ("Account locked", "Аккаунт заблокирован")),
                ("st-key", ("Password recovery", "Восстановление пароля")), ("st-password", ("Password changed", "Пароль изменён"))]],
         pair=("st-",)),
    dict(id="retention", brand=CAS, title=("Bring<br />them back", "Вернуть<br />игрока"),
         lead=("Banners for cashback, promo codes and offers with a timer.", "Баннеры для кешбэка, промокодов и предложений с таймером."),
         rows=[[("cash-1", None), ("cash-2", None), ("cash-3", None)], [("offer-1", None), ("offer-2", None), ("code-1", None)]]),
]
# Pictures without a visible caption still need a text alternative.
ALT = {"card": ("Deposit bonus card", "Карточка бонуса на депозит"), "pop-": ("Deposit bonus banner", "Баннер бонуса на депозит"),
       "cash": ("Cashback banner", "Баннер кешбэка"), "offe": ("Special offer banner", "Баннер специального предложения"),
       "code": ("Promo code banner", "Баннер с промокодом")}


def ver(path):
    return f"{path}?v=" + hashlib.md5((ROOT / path).read_bytes()).hexdigest()[:8]


def figure(item, brand, lang, up):
    name, cap, *ratio = item
    path = f"assets/marketing/{name}.webp"
    w, h = Image.open(ROOT / path).size
    alt = f"{brand}: {T(cap or ALT[name[:4]], lang)}"
    caption = f"<figcaption>{e(T(cap, lang))}</figcaption>" if cap else ""
    return (f'          <figure class="mk-fig" style="--r:{ratio[0] if ratio else w / h:.4f}"><img src="{up}{ver(path)}" width="{w}" height="{h}" '
            f'loading="lazy" decoding="async" alt="{e(alt)}" />{caption}</figure>')


def section(s, idx, lang, up):
    brand, color, slide = s["brand"]
    rows = []
    for row in s["rows"]:
        if isinstance(row, tuple):
            rows.append(f'        <p class="mk-label">{e(T(row, lang))}</p>')
            continue
        pair = " mk-row--pair" if row[0][0].startswith(s.get("pair", ("-",))) else ""
        rows.append(f'        <div class="mk-row{pair}">\n' + "\n".join(figure(i, brand, lang, up) for i in row) + "\n        </div>")
    return f'''    <section class="sl-sec" id="{s["id"]}" style="--cs:{color};--slide:{slide}">
{sec_head(idx, s, lang, brand)}
      <div class="mk-rows">
{chr(10).join(rows)}
      </div>
    </section>'''


def cover(lang, up):
    """Two squares side by side: one key picture per brand."""
    halves = [(XYZ, "hood"), (CAS, "ad-square")]
    return "\n".join(
        f'        <div class="case__media" style="--c1:{color};--c2:{slide}"><div class="case__parallax stage">'
        f'<img src="{up}{ver(f"assets/marketing/{name}.webp")}" width="1" height="1" alt="{e(brand)}" /></div></div>'
        for (brand, color, slide), name in halves)


def page(lang):
    up, name = "../" if lang == "ru" else "", T(TITLE, lang)
    title = f"{name} — bookmaker.XYZ, Caswino | Mikita Yurkevich"
    meta = head(lang, "marketing.html", title, T(DESC, lang), "assets/marketing/og.jpg", up, "CollectionPage", (TITLE, "marketing.html"), "Marketing design")
    facts = "\n".join(f'        <div data-fade><dt>{e(T(k, lang))}</dt><dd>{e(T(v, lang))}</dd></div>' for k, v in META)
    return f'''<!doctype html>
<!-- Generated by scripts/build_marketing.py — edit texts there, not here. -->
<html lang="{lang}">
<head>
{meta}
  <link rel="stylesheet" href="{up}{ver("marketing.css")}" />
</head>
<body class="cs-page sl-page" style="--cs:var(--accent)">
{nav(lang, "marketing.html")}

  <main>
    <section class="cs-hero">
      <a href="index.html" class="cs-back" data-transition data-fade>{e(T(BACK_HOME, lang))}</a>
      <div class="cs-hero__top" data-fade><span>{e(T(EYEBROW, lang))}</span></div>
      <h1 class="cs-hero__title">{lines(name)}</h1>
      <p class="cs-hero__lead" data-fade>{e(T(LEAD, lang))}</p>
      <dl class="cs-meta">
{facts}
      </dl>
      <div class="stats">
{stats(STATS, lang)}
      </div>
    </section>

    <section class="cs-cover">
      <div class="cs-cover__frame mk-cover">
{cover(lang, up)}
      </div>
    </section>

    <div class="sl-slides">
{(chr(10) * 2).join(section(s, i + 1, lang, up) for i, s in enumerate(SECTIONS))}
    </div>

    <p class="sl-note">{e(T(NOTE, lang))}</p>

{next_link("slots.html", T(NEXT, lang), T(HUB["title"], lang), T(("Hot Queen, Candy Lab, Midnight Mail", "Hot Queen, Candy Lab, Midnight Mail"), lang), UI[lang]["cursor_next"])}
  </main>

{footer(lang, up, T(CONTACT, lang))}'''


if __name__ == "__main__":
    for lang in ("en", "ru"):
        (ROOT if lang == "en" else ROOT / "ru").joinpath("marketing.html").write_text(page(lang), encoding="utf-8")
        print("wrote", lang, "marketing.html")
