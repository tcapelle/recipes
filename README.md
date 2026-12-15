# Cape’s Kitchen

[Browse recipes](https://tcapelle.github.io/recipes/) · [Ver recetas](https://tcapelle.github.io/recipes/es/)

**One folder, one recipe.** Add `apple-tart/recipe.md` at the root of this repo and push to `main`. GitHub Pages publishes it at `/recipes/apple-tart/`. The site builds its own index, so the Recipes tab on the main Quarto site stays as it is.

## A recipe for adding a recipe

Start with the [reusable Codex prompt](#start-from-photos-with-codex) or write the Markdown yourself using the example below.

### 1. Pick a folder name

Use lowercase letters and digits, with single hyphens between words. The folder name becomes part of the URL. The site reserves `es` and `assets`.

```text
apple-tart/
├── recipe.md           # Required English recipe
├── recipe.es.md        # Optional Chilean Spanish translation
└── images/             # Optional, shared by both languages
    ├── cover.webp
    └── 01-apples.webp
```

On GitHub, use **Add file → Create new file** and enter `apple-tart/recipe.md` as the filename. To work locally, run `mkdir apple-tart` from the repository root and create the file in your editor.

<details>
<summary>First time working locally?</summary>

```sh
git clone https://github.com/tcapelle/recipes.git
cd recipes
mkdir apple-tart
```

</details>

### 2. Write the recipe

Copy this into `apple-tart/recipe.md`. It works as written, even without photos.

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

1. **Prepare the pastry.** Heat the oven to 200 °C. Unroll the pastry onto a lined tray and prick it with a fork.
2. **Add the apples.** Arrange the slices in overlapping rows and bake for 30 minutes, until golden.
```

Keep the `# Title`, a short plain-text description and the exact headings `## Ingredients` and `## Method`. Bullets become a checklist and numbered steps become the method. The YAML between the `---` lines is optional. Add extra sections such as `## Variations` or `## Kitchen notes` after the method.

### 3. Add a cover and step photos (optional)

Save web-ready copies directly in `apple-tart/images/`. Use lowercase extensions `.webp`, `.jpg`, `.jpeg` or `.png`. Keep camera originals outside the repo. **Every committed file is public**, even when the site doesn’t display it.

For example, with `cwebp` installed, make a metadata-free copy of a landscape photo.

```sh
mkdir -p apple-tart/images
cwebp -q 81 -resize 1440 0 -metadata none ~/Pictures/apples.jpg -o apple-tart/images/01-apples.webp
```

For a cover, add `cover: images/cover.webp` alongside `categories:` in the YAML header once the file exists. For a gallery, append the following section. Put the pictures in cooking order with one image per line. The text in brackets becomes the caption.

```markdown
## Photos

![Thin apple slices arranged in overlapping rows.](images/01-apples.webp)
```

The build copies only the cover and gallery images. Match filenames exactly, including capitalisation.

### 4. Add Chilean Spanish (optional)

Write all Spanish recipes in **Chilean Spanish (`es-CL`)**. Use the everyday words you’d hear in a Chilean kitchen, from the title and ingredient list to the steps, notes and photo captions. Keep the author’s voice, quantities and units.

| English | Chilean Spanish |
| --- | --- |
| zucchini | zapallito italiano |
| waffle / waffle iron | waffle / wafflera |
| blender | juguera |
| fridge | refrigerador or refri |
| juice | jugo |
| spring onion | cebollín |
| cabbage | repollo |
| chilli | ají |

Save the translation as `apple-tart/recipe.es.md`. Keep the same folder, image paths and YAML keys (`categories`, `cover`, `facts`). Translate category names, fact labels and values. Update links to match translated section headings. Use these exact headings so the build can find each section.

| English heading | Chilean Spanish heading |
| --- | --- |
| `## Ingredients` | `## Ingredientes` |
| `## Method` | `## Preparación` |
| `## Photos` | `## Fotos` |

When both files exist, the site automatically adds the 🇨🇱 **Español** switch and publishes the translation under `/recipes/es/`. Compare [Zucchini Waffles](zucchini-waffles/recipe.md) with [Waffles de zapallito italiano](zucchini-waffles/recipe.es.md).

### 5. Preview locally

From the repository root, use [uv](https://docs.astral.sh/uv/) to run the [Python build](build.py) with its declared dependencies.

```sh
uv run build.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Open [the index](http://127.0.0.1:8000/) and [the new recipe](http://127.0.0.1:8000/apple-tart/). Check the ingredient boxes, photo captions and print preview. If you added Spanish, try the flag switch to [the translation](http://127.0.0.1:8000/es/apple-tart/).

After edits, rerun `uv run build.py` in another terminal and refresh the browser. The build replaces `_site/` each time. Edit the source files in the recipe folder.

### 6. Publish

On GitHub, commit your files to `main` or merge your pull request. From a local checkout on `main`, stage the recipe and any optional files you created. Review the list before committing.

```sh
git add apple-tart/recipe.md
# Uncomment the lines that apply to your recipe.
# git add apple-tart/recipe.es.md
# git add apple-tart/images/cover.webp apple-tart/images/01-apples.webp
git diff --cached --stat
git commit -m "Add apple tart"
git push origin main
```

Follow [Publish recipes](https://github.com/tcapelle/recipes/actions/workflows/pages.yml), then open the [live cookbook](https://tcapelle.github.io/recipes/). With one recipe, the home page shows it in full. Adding the second creates an index while keeping the original URL. The Spanish index lists available translations.

## Start from photos with Codex

To repeat the [Ginger Beer](ginger-beer/recipe.md) workflow, attach your photos or provide their local folder. Replace the bracketed details and paste this prompt into Codex.

For a video like [Kimchi Fried Rice](kimchi-fried-rice/recipe.md), provide the local video path instead. Ask Codex to select one clear frame per cooking stage, check the audio for measurements and keep the original video local.

```text
Create a recipe for [dish] in [folder-name]/ using the photos in [location]
and these notes [ingredients, quantities, timing and variations].

Follow README.md and use ginger-beer/ as the example. Read the photos in
order. Mark inferred quantities and timings as estimates, and flag anything
important that I need to confirm.

Write recipe.md in English and recipe.es.md in Chilean Spanish (es-CL).
Use the Chilean vocabulary in README.md throughout, including captions.
For example, translate zucchini as “zapallito italiano”. Keep quantities
and units the same in both languages.

Make metadata-free WebP copies of the step photos, with captions in each
language. Keep the originals private.
Generate a transparent 3:2 watercolour cover of the finished dish and its
main ingredients, matching the style of ginger-beer/images/cover.webp.
Save it as images/cover.webp inside the new recipe folder.

Build locally and check both pages and the language switch. Share the
preview links and list any assumptions you made.
```

---

The site uses [Fraunces](https://github.com/undercasetype/Fraunces), [DM Sans](https://github.com/googlefonts/dm-fonts) and [flag-icons](https://github.com/lipis/flag-icons). Their licenses are included with the assets.
