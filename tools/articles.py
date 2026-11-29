"""Loads the articles an admin writes in content/articles/ and prepares any uploaded pictures."""
import datetime
import re
from html import unescape
from pathlib import Path

import yaml
from markdown_it import MarkdownIt
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
MD = MarkdownIt("js-default")   # raw HTML typed into an article is shown as text, never run


def picture(meta, slug):
    """An uploaded photo wins over the chosen stock picture. Resizing also strips location data."""
    upload = str(meta.get("upload") or "").lstrip("/")
    if upload:
        src = (ROOT / upload).resolve()
        if src.is_file() and src.is_relative_to(ROOT / "uploads"):
            im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
            im.thumbnail((1600, 1600))
            im.save(ROOT / "assets/img" / f"up-{slug}.webp", quality=84)
            return f"up-{slug}"
        print(f"WARNING {slug}: picture {upload} not found")
    name = str(meta.get("picture") or "art-elderly")
    return name if (ROOT / "assets/img" / f"{name}.webp").is_file() else "art-elderly"


def sections(body):
    """Split at each '## Heading' so every section becomes one click-through screen."""
    html = MD.render(body).replace('src="/uploads/', 'src="../uploads/').replace('src="uploads/', 'src="../uploads/')
    bits = re.split(r"<h2>(.*?)</h2>", html, flags=re.S)
    parts = [("Introduction", bits[0])] if bits[0].strip() else []
    parts += [(unescape(re.sub("<[^>]+>", "", h)).strip(), c) for h, c in zip(bits[1::2], bits[2::2])]
    return parts or [("Article", "")]


def load():
    items = []
    for f in sorted((ROOT / "content/articles").glob("*.md")):
        try:
            _, front, body = re.split(r"^---\s*$", f.read_text(encoding="utf-8-sig"), maxsplit=2, flags=re.M)
            meta = yaml.safe_load(front)
            if meta.get("published") is not True:
                continue
            slug = re.sub(r"[^a-z0-9]+", "-", f.stem.lower()).strip("-")
            date = meta.get("date") or datetime.date.today()
            if isinstance(date, str):
                date = datetime.date.fromisoformat(date[:10])
            items.append(dict(slug=slug, title=str(meta["title"]), category=str(meta.get("category") or "General"),
                              summary=str(meta.get("summary") or ""), date=date, image=picture(meta, slug),
                              reviewed_by=str(meta.get("reviewed_by") or "").strip(), parts=sections(body)))
        except Exception as error:   # one broken article must not stop the whole site
            print(f"WARNING skipped {f.name}: {error}")
    return sorted(items, key=lambda a: (a["date"], a["title"]), reverse=True)
