# /// script
# requires-python = ">=3.11"
# dependencies = ["jinja2==3.1.6", "markdown-it-py==4.0.0", "pyyaml==6.0.3"]
# ///
"""Build the recipe collection. Run with `uv run build.py`."""

import re
import shutil
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markdown_it import MarkdownIt

ROOT = Path(__file__).parent
OUTPUT = ROOT / "_site"
templates = Environment(
    loader=FileSystemLoader(ROOT / "_templates"),
    autoescape=True,
    undefined=StrictUndefined,
    trim_blocks=True,
    lstrip_blocks=True,
)
markdown = MarkdownIt("commonmark", {"html": False})
spanish = yaml.safe_load((ROOT / "_templates/es.yml").read_text())


def translate(lang):
    return spanish.__getitem__ if lang == "es" else str


def read_recipe(path, lang):
    tr = translate(lang)
    slug = path.parent.name
    if slug in {"es", "assets"} or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise ValueError(f"{path}: use a lowercase, hyphenated folder name")
    body = path.read_text()
    meta = {}
    if body.startswith("---\n"):
        _, header, body = body.split("---\n", 2)
        meta = yaml.safe_load(header) or {}
    intro, *parts = re.split(r"^## (.+)$", body, flags=re.MULTILINE)
    title, description = intro.strip().split("\n", 1)
    sections = dict(zip(parts[::2], parts[1::2]))
    if not title.startswith("# ") or not {tr("Ingredients"), tr("Method")} <= sections.keys():
        raise ValueError(f"{path}: expected # Title, ## {tr('Ingredients')} and ## {tr('Method')}")

    photos = []
    for token in markdown.parse(sections.pop(tr("Photos"), "")):
        for child in token.children or []:
            if child.type == "image":
                photos.append({"src": child.attrGet("src"), "alt": child.content})

    # Publish only images referenced by the recipe, never the whole camera roll.
    cover = meta.get("cover")
    for image in [cover, *(photo["src"] for photo in photos)]:
        if not image:
            continue
        file = Path(image)
        if file.parent != Path("images") or file.suffix not in {".webp", ".png", ".jpg", ".jpeg"}:
            raise ValueError(f"{path}: expected a local photo in images/, got {image}")
        destination = OUTPUT / slug / file
        destination.parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(path.parent / file, destination)

    return dict(
        slug=slug, source=path.name, title=title[2:].strip(), description=description.strip(),
        categories=meta.get("categories", []), facts=meta.get("facts", {}),
        cover=cover, photos=photos,
        ingredients=markdown.render(sections.pop(tr("Ingredients"))),
        method=markdown.render(sections.pop(tr("Method"))),
        notes={heading: markdown.render(text) for heading, text in sections.items()},
    )


def write_page(lang, page, *, bilingual, **context):
    prefix = "es/" if lang == "es" else ""
    destination = OUTPUT / prefix / page
    depth = len(destination.relative_to(OUTPUT).parts)
    template = "recipe.html" if "recipe" in context else "index.html"
    html = templates.get_template(template).render(
        root="../" * depth or "./", lang=lang, tr=translate(lang), prefix=prefix,
        bilingual=bilingual, page=page, **context,
    )
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "index.html").write_text(html)


def main():
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    shutil.copytree(ROOT / "_assets", OUTPUT / "assets")
    sources = sorted(ROOT.glob("*/recipe.md"))
    if not sources:
        raise ValueError("No recipe folders found")
    collections = {"en": [], "es": []}
    for source in sources:
        translation = source.with_name("recipe.es.md")
        for lang, path in [("en", source), ("es", translation)]:
            if not path.exists():
                continue
            recipe = read_recipe(path, lang)
            collections[lang].append(recipe)
            write_page(lang, recipe["slug"] + "/", bilingual=translation.exists(), recipe=recipe)

    bilingual = bool(collections["es"])
    for lang, recipes in collections.items():
        if not recipes:
            continue
        if len(sources) == 1:
            write_page(lang, "", bilingual=bilingual, recipe=recipes[0])
        else:
            write_page(lang, "", bilingual=bilingual, recipes=recipes)
    print(f"Built {len(sources)} recipe(s) in {OUTPUT}")


if __name__ == "__main__":
    main()
