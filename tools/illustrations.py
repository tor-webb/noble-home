"""Original illustrations for the service and article pictures, rendered to 1920x1080.
Run: python3 tools/illustrations.py   (needs playwright + pillow). Real photos added later replace them."""
import io
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
NAVY, BLUE, TEAL, GREEN, CORAL, GOLD, WHITE = "#0B2A4A", "#1F7FD1", "#12998B", "#3AAA5A", "#EC7455", "#F4B545", "#FFFFFF"
SKIN, SKIN2, SKIN3, HAIR, GREY = "#8D5536", "#A96B45", "#754329", "#231815", "#D9DDE3"


def r(x, y, w, h, fill, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'


def c(x, y, rad, fill, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{fill}" {extra}/>'


def p(d, fill="none", stroke="", width=0, extra=""):
    s = f'stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{fill}" {s} {extra}/>'


def t(x, y, text, size, fill, anchor="middle"):
    return f'<text x="{x}" y="{y}" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{text}</text>'


def face(x, y, s=1.0, skin=SKIN, hair=HAIR, style="short", closed=False):
    """Simple friendly head centred on x, y."""
    back = {"bun": c(0, -112, 52, hair) + c(0, -8, 108, hair), "short": c(0, -14, 100, hair), "wrap": c(0, -18, 114, CORAL) + c(58, -112, 36, CORAL),
            "cap": c(0, -10, 100, hair), "baby": ""}[style]
    front = {"bun": p("M-92 -18Q-70 -108 12 -100Q86 -94 92 -22Q40 -44 8 -72Q-30 -28 -92 -18Z", hair),
             "short": p("M-92 -20Q-82 -108 0 -106Q82 -108 92 -20Q60 -72 0 -70Q-60 -72 -92 -20Z", hair),
             "wrap": p("M-96 -22Q-84 -118 0 -116Q86 -118 96 -22Q50 -66 0 -62Q-52 -66 -96 -22Z", CORAL) + p("M-60 -88Q0 -104 62 -84", stroke=GOLD, width=12),
             "cap": p("M-96 -30Q-88 -124 0 -122Q88 -124 96 -30Q0 -62 -96 -30Z", TEAL), "baby": ""}[style]
    eyes = (p("M-48 2q14 12 28 0M20 2q14 12 28 0", stroke=HAIR, width=8) if closed else
            p("M-48 6q14 -18 28 0M20 6q14 -18 28 0", stroke=HAIR, width=8))
    return (f'<g transform="translate({x} {y}) scale({s})">{back}{c(-90, 8, 18, skin)}{c(90, 8, 18, skin)}{c(0, 0, 92, skin)}{front}{eyes}'
            f'{p("M-30 40Q0 68 30 40", stroke="#fff", width=10)}{c(-52, 30, 14, CORAL, 'opacity=".35"')}{c(52, 30, 14, CORAL, 'opacity=".35"')}</g>')


def torso(x, y, w, fill, h=520):
    return p(f"M{x - w / 2} {y + h}V{y + 130}Q{x - w / 2} {y} {x} {y}Q{x + w / 2} {y} {x + w / 2} {y + 130}V{y + h}Z", fill)


def arm(d, skin, sleeve=None, width=56):
    return (p(d, stroke=sleeve, width=width + 20) if sleeve else "") + p(d, stroke=skin, width=width)


def plant(x, y):
    return (p(f"M{x} {y}q-70 -90 -20 -190q60 70 20 190Z", GREEN) + p(f"M{x} {y}q80 -60 130 -150q-110 0 -130 150Z", TEAL)
            + p(f"M{x} {y}q-100 -20 -140 -110q100 0 140 110Z", TEAL) + p(f"M{x - 55} {y - 5}h110l-18 100h-74Z", CORAL))


def window(x, y):
    return r(x, y, 260, 300, WHITE, 24, 'opacity=".75"') + p(f"M{x + 130} {y}v300M{x} {y + 150}h260", stroke="#BFD9EA", width=14)


def scene(bg1, bg2, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1600 900">'
            f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></linearGradient></defs>'
            f'{r(0, 0, 1600, 900, "url(#g)")}{c(800, 430, 370, WHITE, 'opacity=".55"')}{body}</svg>')


def table(colour="#E8CBA8"):
    return r(0, 720, 1600, 180, colour) + r(0, 720, 1600, 16, "#D9B58C")


def shadow(x, y, w):
    return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="22" fill="{NAVY}" opacity=".13"/>'


ART = {}

ART["post-delivery"] = scene("#FFE9E2", "#FDF6EC", window(170, 110) + plant(1360, 700)
    + torso(760, 380, 440, TEAL) + face(730, 250, 1.45, SKIN2, style="wrap", closed=True)
    + f'<g transform="rotate(-18 880 590)"><ellipse cx="880" cy="590" rx="210" ry="125" fill="{WHITE}"/>{p("M700 590q180 110 370 10", stroke="#F6C9BC", width=26)}</g>'
    + face(990, 500, .8, SKIN2, style="baby", closed=True) + p("M920 470q70 -80 140 0", stroke=WHITE, width=40)
    + arm("M590 520Q640 740 940 660", SKIN2, TEAL, 70))

ART["post-surgery"] = scene("#E3F1FC", "#EFFAF7", window(180, 100) + r(1140, 420, 300, 40, "#C9D8E6", 12)
    + r(300, 640, 1000, 90, "#8FB4D4", 30) + r(320, 720, 36, 130, NAVY) + r(1244, 720, 36, 130, NAVY)
    + r(930, 430, 270, 230, WHITE, 90) + torso(1010, 440, 280, GOLD, 240) + face(1020, 330, 1.05, SKIN3)
    + r(760, 590, 520, 100, "#BFE3DD", 50)
    + torso(560, 360, 330, BLUE, 480) + face(570, 250, 1.15, SKIN, style="cap") + arm("M650 470Q760 590 900 560", SKIN, BLUE)
    + p("M520 390v90q60 70 110 0v-90", stroke=NAVY, width=14) + c(575, 535, 26, GREY, f'stroke="{NAVY}" stroke-width="10"'))

ART["wound-care"] = scene("#E5F6F1", "#F4FAFD", table()
    + shadow(800, 720, 520) + arm("M180 690Q700 560 1250 610", SKIN2, width=190) + c(1290, 610, 92, SKIN2)
    + p("M1320 560q90 -20 130 20M1340 610q90 0 130 30M1320 660q70 20 100 50", stroke=SKIN2, width=44)
    + f'<g transform="rotate(-8 790 600)">{r(640, 500, 300, 210, WHITE, 28)}{r(690, 545, 200, 120, "#E7EEF4", 14)}{p("M790 570v70M755 605h70", stroke=TEAL, width=22)}</g>'
    + arm("M520 140Q600 360 700 480", "#7FC8F0", "#2E6F9E", 76) + c(715, 500, 54, "#7FC8F0")
    + arm("M1120 140Q1020 360 900 520", "#7FC8F0", "#2E6F9E", 76) + c(885, 535, 54, "#7FC8F0")
    + r(190, 600, 130, 120, WHITE, 20) + p("M255 630v60M225 660h60", stroke=CORAL, width=18))

ART["blood-pressure"] = scene("#E6F0FF", "#F1FBF8", table() + shadow(800, 730, 420)
    + p("M960 520C1200 460 1230 700 1080 690", stroke=NAVY, width=24)
    + r(540, 180, 500, 540, WHITE, 70, f'stroke="{GREY}" stroke-width="10"') + r(600, 245, 380, 290, "#CDEBDD", 30)
    + t(955, 345, "SYS", 34, NAVY, "end") + t(765, 365, "120", 110, NAVY) + t(955, 470, "DIA", 34, NAVY, "end") + t(765, 490, "80", 110, NAVY)
    + c(790, 625, 52, BLUE) + p("M775 625l12 12 22-24", stroke=WHITE, width=12) + c(650, 625, 24, GREY) + c(930, 625, 24, GREY)
    + r(1080, 610, 330, 130, BLUE, 40) + r(1115, 640, 260, 22, "#8FC3F0", 11)
    + p("M300 420c0-90 120-90 130 0c10-90 130-90 130 0c0 90-130 170-130 170s-130-80-130-170Z", CORAL) + p("M300 470h75l28-55 45 105 30-50h82", stroke=WHITE, width=16))

ART["elderly-care"] = scene("#FFF1DC", "#EEF8F5", window(180, 110) + plant(1320, 690)
    + r(500, 330, 600, 430, "#7CB8B0", 100) + r(430, 560, 130, 240, "#5FA39B", 55) + r(1040, 560, 130, 240, "#5FA39B", 55)
    + torso(800, 420, 400, BLUE, 480) + face(800, 295, 1.45, SKIN3, GREY)
    + p("M748 350q52 26 104 0", stroke=GREY, width=22)
    + c(733, 295, 40, "none", f'stroke="{NAVY}" stroke-width="10"') + c(867, 295, 40, "none", f'stroke="{NAVY}" stroke-width="10"') + p("M773 295h54", stroke=NAVY, width=10)
    + p("M740 430l60 80 60-80", stroke=WHITE, width=18))

ART["colostomy"] = scene("#F1EBFB", "#EFF8FC", table() + shadow(800, 745, 320)
    + p("M700 170h200q110 40 110 260v150q0 150-210 150t-210-150V430q0-220 110-260Z", "#EBCDB0", "#C9A584", 12)
    + c(800, 340, 135, "#F8E8D8", 'stroke="#C9A584" stroke-width="10"') + c(800, 340, 62, WHITE, 'stroke="#C9A584" stroke-width="12"')
    + r(735, 700, 130, 55, WHITE, 18, 'stroke="#C9A584" stroke-width="8"')
    + r(260, 500, 190, 220, WHITE, 28) + r(260, 560, 190, 70, TEAL) + c(1240, 640, 90, WHITE) + c(1240, 640, 38, GREY)
    + r(1130, 420, 90, 170, "#8FC3F0", 24) + r(1148, 385, 54, 45, NAVY, 10))

ART["injections"] = scene("#E4F3FB", "#F3FAF5", table() + shadow(800, 745, 470)
    + f'<g transform="rotate(-35 800 450)">{r(500, 385, 520, 130, WHITE, 20, f"stroke=\'{NAVY}\' stroke-width=\'14\'")}{r(640, 398, 366, 104, "#7CC6E8", 10)}'
    + "".join(p(f"M{x} 385v48", stroke=NAVY, width=10) for x in range(580, 981, 80))
    + r(1020, 415, 60, 70, NAVY, 10) + p("M1085 450h190", stroke="#7D8A99", width=12) + r(330, 430, 170, 40, GREY, 8)
    + r(290, 360, 50, 180, NAVY, 20) + r(470, 345, 36, 210, NAVY, 14) + "</g>"
    + r(1120, 480, 190, 260, WHITE, 36, f'stroke="{GREY}" stroke-width="8"') + r(1150, 430, 130, 66, TEAL, 14) + r(1120, 560, 190, 100, "#CDEBDD")
    + p("M1215 580v60M1185 610h60", stroke=TEAL, width=18))

ART["blood-sugar"] = scene("#FFEDE8", "#EEF4FF", table() + shadow(800, 745, 360)
    + r(590, 150, 420, 520, NAVY, 130) + r(645, 220, 310, 250, "#CDEBDD", 36) + t(800, 360, "5.6", 120, NAVY) + t(800, 430, "mmol/L", 40, NAVY)
    + c(800, 560, 46, BLUE) + c(690, 560, 24, WHITE) + c(910, 560, 24, WHITE)
    + r(760, 660, 80, 120, WHITE, 12, f'stroke="{GREY}" stroke-width="8"') + r(778, 735, 44, 45, GOLD)
    + p("M340 400q80 115 80 170a80 80 0 0 1-160 0q0-55 80-170Z", CORAL)
    + r(1140, 470, 150, 270, WHITE, 36, f'stroke="{GREY}" stroke-width="8"') + r(1140, 540, 150, 100, TEAL) + r(1160, 430, 110, 50, NAVY, 12))

ART["ng-feeding"] = scene("#E8F5FB", "#F5F1FD", window(180, 100)
    + r(380, 230, 90, 620, "#8FB4D4", 30) + r(420, 640, 900, 90, "#8FB4D4", 30) + r(480, 330, 330, 330, WHITE, 100)
    + torso(690, 440, 340, "#9FD3CB", 260) + face(680, 325, 1.2, SKIN2, GREY, "bun")
    + p("M690 345C760 360 830 420 880 400C960 360 950 250 1110 270", stroke=GOLD, width=12) + c(690, 345, 9, GOLD)
    + r(1180, 160, 18, 590, "#7D8A99", 8) + p("M1100 170h100", stroke="#7D8A99", width=18)
    + r(1050, 180, 120, 200, WHITE, 28, f'stroke="{TEAL}" stroke-width="10"') + r(1062, 260, 96, 108, "#F7E2B5", 18)
    + r(600, 610, 700, 110, "#BFE3DD", 50))

ART["art-bp"] = scene("#EAF1FF", "#FFF6EA", table() + shadow(800, 745, 520)
    + f'<g transform="rotate(-6 640 460)">{r(430, 180, 420, 560, WHITE, 28)}{r(560, 150, 160, 70, NAVY, 18)}'
    + "".join(p(f"M490 {y}h300", stroke="#C9D8E6", width=14) for y in range(300, 661, 72)) + p("M495 372l60 -30 55 45 70 -70 90 35", stroke=CORAL, width=14) + "</g>"
    + p("M1050 550C900 690 830 520 780 700", stroke=NAVY, width=22)
    + c(1060, 450, 170, WHITE, f'stroke="{NAVY}" stroke-width="30"') + p("M1060 450l70 -75", stroke=CORAL, width=16) + c(1060, 450, 20, NAVY)
    + "".join(p(f"M1060 {450 - 128}v28", stroke=NAVY, width=10, extra=f'transform="rotate({a} 1060 450)"') for a in range(-120, 121, 40)))

ART["art-elderly"] = scene("#FFF0E4", "#EAF7F4", window(190, 100) + plant(1370, 690)
    + torso(650, 430, 360, TEAL, 480) + face(650, 310, 1.3, SKIN3, GREY) + torso(950, 460, 340, CORAL, 450) + face(950, 350, 1.2, SKIN2, style="bun")
    + arm("M760 640Q820 720 880 650", SKIN3, TEAL)
    + p("M770 150c0-60 80-60 85 0c5-60 85-60 85 0c0 60-85 110-85 110s-85-50-85-110Z", CORAL))


def main():
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1920, "height": 1080})
        for name, svg in ART.items():
            page.set_content(f'<body style="margin:0">{svg}</body>')
            Image.open(io.BytesIO(page.screenshot())).convert("RGB").save(ROOT / "assets/img" / f"{name}.webp", quality=90, method=6)
        browser.close()
    print(len(ART), "illustrations rendered")


if __name__ == "__main__":
    main()
