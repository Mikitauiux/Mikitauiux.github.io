"""Copies art and video of the slot games into assets/slots/<game>/.

The sources live next to this repo on the author's machine (../showcase, ../ai-creator-portfolio,
../candy-lab, ../ocean-slot, ../New Slot, ../slots-capture). Run only when the source art changes,
for every game or only for the named ones:
    python scripts/prepare_slots.py [hot-queen ...]
Needs Pillow. Images are saved as WebP no wider than 1600 px; video files are copied as they are.
"""
import shutil
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parent
OUT = ROOT / "assets" / "slots"
SHOW, PORT, CANDY, HQ, CAP = "showcase/", "ai-creator-portfolio/", "candy-lab/assets/", "ocean-slot/client/main-game/public/assets/", "slots-capture/hd/"
HQ_ART, GM, GM_ART = "ocean-slot/art/anim/tide-gemini/", "New Slot/client/public/game/info/", "New Slot/art/"

FILES = {
    "hot-queen": {
        "desk.mp4": CAP + "hot-queen-web.mp4", "desk.jpg": CAP + "hot-queen.jpg",
        "phone.mp4": CAP + "hot-queen-phone.mp4", "phone.jpg": CAP + "hot-queen-phone.jpg",
        **{n: CAP + f"hq12/{n}.jpg" for n in ("wave-1", "wave-2", "wave-3", "look-old", "board-siren", "board-treasury", "board-heart", "board-pearl",
                                              "win-big", "win-mega", "win-epic", "win-max")},
        "b-siren": HQ_ART + "15-queen-singing-v4.png", "b-treasury": HQ_ART + "16-queen-treasure-v4.png", "b-heart": HQ_ART + "queen-shell-heart-v4.png",
        "h-octopus": PORT + "img/hq-octopus.webp", "h-first": PORT + "img/hq-queen-first.webp", "h-guardian": PORT + "img/hq-guardian.webp",
        "h-gacha": PORT + "img/hq-gacha.webp", "h-anime": SHOW + "deck/queen-full.webp", "queen": HQ_ART + "15-queen-v1-x2.png",
        **{f"s{i}": HQ + f"info-tide/sym{i}.webp" for i in range(9)}, "pearl": HQ + "info-tide/pearl.webp",
    },
    "gangsta-mob": {
        "desk.mp4": CAP + "gangsta-mob-web.mp4", "desk.jpg": CAP + "gangsta-mob.jpg",
        "phone.mp4": CAP + "gangsta-mob-phone.mp4", "phone.jpg": CAP + "gangsta-mob-phone.jpg",
        "trailer.mp4": CAP + "gangsta-mob-trailer.mp4", "trailer.jpg": CAP + "gangsta-mob-trailer.jpg",
        "showcase.mp4": CAP + "gangsta-mob-showcase.mp4", "showcase.jpg": CAP + "gangsta-mob-showcase.jpg",
        **{n: CAP + f"gm/{n}.jpg" for n in ("raid-1", "raid-2", "raid-3", "shot-don", "shot-flock", "shot-giant", "shot-secret", "shot-random", "shot-egg",
                                            "win-big", "win-mega", "win-epic")},
        **{f"b-{n}": GM + f"card-{n}.webp" for n in ("don", "flock", "giant", "secret")},
        "look-1": GM_ART + "concepts/keyframe-draft-v0.1.png", "look-2": GM_ART + "concepts/keyframe-v0.5.png", "look-3": CAP + "gm/look-3.png",
        **{f"s-{n}": GM + f"{n}.webp" for n in ("cat", "toast", "rat", "foot", "case", "cup", "die", "cap", "knuck")},
        **{f"p-{n}": GM + f"{n}.webp" for n in ("bonus", "secret", "random")},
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
    if sys.argv[1:] and game not in sys.argv[1:]:
        continue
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
        if name == "queen":  # the file has wide empty margins
            im = im.crop(im.getchannel("A").point(lambda a: 255 * (a > 8)).getbbox())
        im.thumbnail((1600, 1600))
        im.save(OUT / game / f"{name}.webp", quality=86, method=5)
    print(game, len(files), "files")
