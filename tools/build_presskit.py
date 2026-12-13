"""Builds assets/presskit.zip: the logo, the app icon, the screenshots and the store copy,
for press and creators. Run after the screenshots or the logo change:
    python tools/build_presskit.py
"""
import zipfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
GAME = SITE.parent / "conquer" / "Assets" / "_Project"
OUT = SITE / "assets" / "presskit.zip"

FACTS = """Smash & Settle
by Bad Rock Studio (Istanbul)

Release: January 18, 2027, in Early Access on Steam
Early Access: about three months before the full release
Platforms: Windows, macOS and Linux (Steam), Steam Deck
Demo: out now, on the Steam page (Windows, Linux) and in the browser on itch.io:
      https://tyroooo.itch.io/smash-and-settle
Interface languages: English, German, French, Spanish, Brazilian Portuguese, Russian,
Turkish, Japanese, Korean, Simplified Chinese, Thai
Contact: contact@badrockstudios.com
Steam: https://store.steampowered.com/app/5304720/
Website: https://badrockstudios.com
Steam group: https://steamcommunity.com/groups/badrockstudio

Short description
A cozy idle game about smashing and settling. Break open trees, rocks and ore, build huts
and kitchens, give every villager a job and let your islands run themselves. When the purple
corruption creeps in, gather your soldiers and clear its dungeon.

Click everything
Hit trees, rocks, ore veins and the odd giant chest until they crack, then sweep up the
loot.

Hand the work over
Give each villager a job. They chop, mine and carry the loot home on their own, and your
other islands keep working while you're away.

Buy the next island
Each island has resources the last one didn't, and better tools to forge from them.

Clear the dungeons
Creatures pour out of the dungeons and the purple spreads from island to island. Send your
soldiers in and clear them room by room.

Features
- Active when you want, idle when you don't
- No prestige or resets. Every island you buy stays yours
- Skills that change how you play, like a frenzy that doubles your loot
- Puzzles, blessing shrines and villagers who want their lost things back

Pixel art: scale screenshots by whole numbers with nearest-neighbour filtering only,
so the pixels stay sharp.
"""


# The Smash & Settle logo (2026-10-19, the rename), as Steam's library shows it, and the Steam
# pictures made from the capsule art.
CAPSULES = GAME.parent.parent / "Steam" / "Capsules"
CAPSULE_FILES = ["main_capsule_1232x706.png", "header_capsule_920x430.png",
                 "library_hero_3840x1240.png"]


def main():
    logo = next(CAPSULES.glob("library_logo_*.png"))

    root = "Smash and Settle - press kit"
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"{root}/fact_sheet.txt", FACTS)
        z.write(logo, f"{root}/logo/logo_transparent.png")
        z.write(GAME / "Art" / "Icons" / "App" / "app_icon_1024.png", f"{root}/logo/app_icon_1024.png")
        for name in CAPSULE_FILES:
            z.write(CAPSULES / name, f"{root}/key_art/{name}")
        for shot in sorted((SITE / "assets" / "shots").glob("*.png")):
            z.write(shot, f"{root}/screenshots/{shot.name}")
    print(OUT, OUT.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
