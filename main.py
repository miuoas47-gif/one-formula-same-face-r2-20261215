#!/usr/bin/env python3
"""Write the One Formula, Same Face entry text to entry.txt."""

import os
from pathlib import Path

ENTRY = """MIRA VALE—SAME-FACE FORMULA
FACE: 34,long-oval,soft-square jaw; deep-set amber eyes 1 eye-width apart,heavy lids,straight brows,4mm nick L brow; straight nose; full lower/flat upper lip; mole 1cm L of chin; olive porous skin,nose freckles; centre-part black jaw-bob,no fringe.
STYLE+LIGHT: matte gouache,dry-brush grain,flat shadow; only #1E2430 #F2E6CF #B5542D #1F6F6B #D9A441; 4300K key camera-L 45°,shadow→R,teal rim R hair; low contrast,no gloss.
USE: [FACE]+[STYLE]+{scene}+{pose=¾,chin level,eyes lens}+{wear=rust crew-neck}+{cam=85mm,face ⅓ frame,4:5}; seed/char-ref 0.8. NEG: lookalike,wide eyes,arched brows,fringe,extra fingers,3D.
MIRA×3 (nick/mole/L-key): 1 rainy tram,night. 2 archive,lamps behind. 3 snow rooftop,R teal rim.
FAIL/reroll: nick/mole gone/mirrored,eye-gap≠1,shadow→L,6th colour,gloss,hand≠5 fingers. FIX: wide eyes→deep-set/heavy lids; colour creep→relist hex; flipped light→key L/shadow R,never mirror. REUSE: swap FACE only; keep slots/light/check.
"""


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
