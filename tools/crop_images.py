"""One-off: cut the site images out of the concept mockup. Usage: python3 crop_images.py mockup.png
Replace the files in assets/img/ with higher-resolution photos (same names) when available."""
import sys
from pathlib import Path
from PIL import Image, ImageFilter

out = Path(__file__).resolve().parent.parent / "assets" / "img"
m = Image.open(sys.argv[1]).convert("RGB")

def save(name, box, scale):
    im = m.crop(box)
    im = im.resize((im.width * scale, im.height * scale), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(1.5, 60, 2))
    im.save(out / f"{name}.webp", quality=86, method=6)

save("hero", (712, 111, 1536, 420), 2)
xs = [(56,217),(231,386),(400,556),(570,711),(725,867),(881,1015),(1030,1184),(1198,1333),(1347,1488)]
names = ["post-delivery","post-surgery","wound-care","blood-pressure","elderly-care","colostomy","injections","blood-sugar","ng-feeding"]
for n, (a, b) in zip(names, xs):
    save(n, (a, 483, b, 572), 3)
save("art-bp", (297, 815, 405, 887), 4)
save("art-elderly", (888, 815, 990, 887), 4)

# logo mark with white made transparent
logo = m.crop((128, 43, 208, 108)).resize((320, 260), Image.LANCZOS).convert("RGBA")
logo.putdata([(r, g, b, 0 if min(r, g, b) > 232 else 255) for r, g, b, a in logo.getdata()])
logo.save(out / "logo.png", optimize=True)
