"""Copies art and video of the three slot games into assets/slots/<game>/.

The sources live next to this repo on the author's machine (../showcase, ../ai-creator-portfolio,
../candy-lab, ../ocean-slot, ../slots-capture). Run only when the source art changes:
    python scripts/prepare_slots.py
Needs Pillow. Images are saved as WebP no wider than 1600 px; video files are copied as they are.
"""
import shutil
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parent
OUT = ROOT / "assets" / "slots"
SHOW, PORT, CANDY, HQ, CAP = "showcase/", "ai-creator-portfolio/", "candy-lab/assets/", "ocean-slot/client/main-game/public/assets/hq/", "slots-capture/hd/"

FILES = {
    "hot-queen": {
        "logo": SHOW + "art/hq-logo.webp", "queen": SHOW + "deck/queen-full.webp",
        "desk.mp4": CAP + "hot-queen.mp4", "desk.jpg": CAP + "hot-queen.jpg",
        "phone.mp4": CAP + "hot-queen-phone.mp4", "phone.jpg": CAP + "hot-queen-phone.jpg",
        "b-siren": PORT + "img/hq-siren.webp", "b-treasury": PORT + "img/hq-treasury.webp", "b-heart": PORT + "img/hq-heart.webp",
        "h-octopus": PORT + "img/hq-octopus.webp", "h-first": PORT + "img/hq-queen-first.webp", "h-guardian": PORT + "img/hq-guardian.webp",
        "h-gouache": PORT + "img/hq-gouache.webp", "h-gacha": PORT + "img/hq-gacha.webp",
        "wave-1": CAP + "hq-wave-1.png", "wave-2": CAP + "hq-wave-2.png", "wave-3": CAP + "hq-wave-3.png",
        "win-big": SHOW + "deck/hq-big.webp", "win-mega": SHOW + "deck/hq-mega.webp", "win-epic": SHOW + "deck/hq-epic.webp",
        **{f"s{i}": HQ + f"sym{i}.webp" for i in range(9)}, "pearl": SHOW + "deck/pearl.webp",
    },
    "candy-lab": {
        "logo": SHOW + "art/candy-logo.webp",
        "desk.mp4": CAP + "candy-lab.mp4", "desk.jpg": CAP + "candy-lab.jpg",
        "phone.mp4": CAP + "candy-lab-phone.mp4", "phone.jpg": CAP + "candy-lab-phone.jpg",
        **{f"shot-{n}": CAP + f"candy-{n}.png" for n in ("loading", "base", "menu", "portal-out", "intro", "portal-in", "bonus", "win")},
        "b-vault": CANDY + "scatters/scatter-vault.webp", "b-super": CANDY + "scatters/scatter-super.webp",
        "b-secret": CANDY + "scatters/scatter-secret.webp", "b-portal": CANDY + "wild/portal.webp",
        "c-dark": PORT + "img/cl-dark.webp", "c-land": PORT + "img/cl-land.webp", "c-specials": PORT + "img/cl-specials.webp", "c-3d": PORT + "img/cl-3d.webp",
        "p-beauty": PORT + "img/cl-beauty.webp", "p-depth": PORT + "img/cl-depth.webp", "p-paint": PORT + "img/cl-paint.webp",
        "win-big": CANDY + "big-win/big-win.webp", "win-mega": CANDY + "big-win/mega-win.webp", "win-epic": CANDY + "big-win/epic-win.webp",
        **{f"s{i}": CANDY + f"symbols/symbol-{i}.webp" for i in range(12)},
    },
    "midnight-mail": {
        "logo": SHOW + "art/mail-logo.webp",
        "desk.mp4": CAP + "midnight-mail.mp4", "desk.jpg": CAP + "midnight-mail.jpg",
        "phone.mp4": CAP + "midnight-mail-phone.mp4", "phone.jpg": CAP + "midnight-mail-phone.jpg",
        "entry": CAP + "mm-entry.png", "board": CAP + "mm-board.png", "bg": SHOW + "art/mail-bg.webp",
        "sp-coin": SHOW + "art/sp-coin-gold.webp", "sp-holly": SHOW + "art/sp-holly-front.webp", "sp-bag": SHOW + "art/sp-bag-filled.webp",
        "sp-horn": SHOW + "art/sym-HORN.webp", "sp-fs": SHOW + "art/sym-FS.webp",
        "t-night": SHOW + "art/title-3.webp", "t-express": SHOW + "art/title-4.webp", "t-midnight": SHOW + "art/title-5.webp",
    },
}

for game, files in FILES.items():
    (OUT / game).mkdir(parents=True, exist_ok=True)
    for name, src in files.items():
        src = SRC / src
        if not src.exists():
            print("MISSING", game, name, src)
            continue
        if "." in name:  # video and its poster: copied as they are
            shutil.copyfile(src, OUT / game / name)
            continue
        im = Image.open(src)
        im = im.convert("RGBA") if "A" in im.getbands() or im.mode == "P" else im.convert("RGB")
        im.thumbnail((1600, 1600))
        im.save(OUT / game / f"{name}.webp", quality=86, method=5)
    print(game, len(files), "files")
