# Cape’s Kitchen

[Recipes](https://tcapelle.github.io/recipes/) · [Recetas](https://tcapelle.github.io/recipes/es/)

Each recipe lives in a folder named after its URL. The [ginger beer recipe](ginger-beer/recipe.md) and its [Spanish version](ginger-beer/recipe.es.md) share the same [photos](ginger-beer/images/).

## Add a recipe

Create a folder such as `apple-tart/`. Use lowercase letters, digits and hyphens. Put the English recipe in `recipe.md` and any pictures in `images/`. Here's a small example.

```markdown
---
categories: [Dessert]
facts:
  Prep: 15 min
  Bake: 30 min
  Serves: 4
---

# Apple Tart

A crisp puff pastry tart with thin slices of apple.

## Ingredients

- **1 sheet** puff pastry
- **2** apples, thinly sliced

## Method

1. **Prepare the pastry.** Unroll the pastry onto a lined tray and prick it with a fork.
2. **Add the apples.** Arrange the slices in overlapping rows and bake at 200 °C for 30 minutes, until golden.
```

- The YAML header is optional. Add `cover: images/cover.webp` there for a cover illustration or photo.
- Use `## Ingredients` for the checklist and `## Method` for numbered steps. Extra sections such as `## Variations` appear below them.
- To make a gallery, add `## Photos` and one Markdown image per line, such as `![Sliced apples on the pastry.](images/apples.webp)`. The description doubles as a caption. Strip location metadata before committing photos.
- To add Spanish, put `recipe.es.md` beside `recipe.md`. Translate the text and fact labels, using `## Ingredientes`, `## Preparación` and `## Fotos`. The flag in the header links the two versions.

Push to `main` to publish on GitHub Pages. With one recipe, the home page shows it in full. Adding a second folder creates an index automatically. Existing recipe links stay the same. The Spanish index lists available translations.

## Preview locally

With [uv](https://docs.astral.sh/uv/) installed, run the following from the repository root.

```sh
uv run build.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Open [localhost:8000](http://localhost:8000/). Rerun `uv run build.py` after edits. The build reads the Markdown files, renders the HTML in `_templates/`, and copies `_assets/` and referenced photos to `_site/`.

The site uses [Fraunces](https://github.com/undercasetype/Fraunces), [DM Sans](https://github.com/googlefonts/dm-fonts) and [flag-icons](https://github.com/lipis/flag-icons). Their licenses are included with the assets.
