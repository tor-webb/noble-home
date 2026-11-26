"""Put full-size photos in photos/ named as in PHOTOS.md (jpg, png or webp), then run:
    python3 tools/add_photos.py && python3 tools/build.py
Each photo is centre-cropped and sized for the site. Small photos are refused, never stretched."""
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SLOTS = ["hero", "post-delivery", "post-surgery", "wound-care", "blood-pressure", "elderly-care", "colostomy",
         "injections", "blood-sugar", "ng-feeding", "art-bp", "art-elderly"]


def target(name):
    return (2560, 1440) if name == "hero" else (1920, 1080)


done = 0
for f in sorted((ROOT / "photos").iterdir()):
    if f.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
        continue
    if f.stem not in SLOTS:
        print(f"SKIPPED {f.name}: unknown name. Use one of: {', '.join(SLOTS)}")
        continue
    im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
    w, h = target(f.stem)
    # largest 16:9 area available in the source
    usable = min(im.width, im.height * 16 // 9)
    if usable < 1280:
        print(f"SKIPPED {f.name}: too small ({im.width}x{im.height}). Use at least 1920x1080.")
        continue
    w, h = (w, h) if usable >= w else (usable, usable * 9 // 16)
    out = ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(0.5, 0.4))
    out.save(ROOT / "assets/img" / f"{f.stem}.webp", quality=82, method=6)  # also drops location data
    print(f"OK {f.name} -> {w}x{h}")
    done += 1
print(done, "photo(s) updated")
