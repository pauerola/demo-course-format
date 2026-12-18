# Data Science and Software Engineering in Python

A [Quarto book](https://quarto.org/docs/books/) by the Jean Golding Institute.

You need [Quarto](https://quarto.org/docs/get-started/) and [uv](https://docs.astral.sh/uv/). uv installs the Python packages the first time you run one of these:

- `uv run quarto preview` to view the book while editing
- `uv run quarto render` to build the book into `_book/`
- `uv run quarto publish gh-pages` to publish it

The first build runs all the code, which takes several minutes and needs an internet connection to download two of the datasets. After that, a page's code only runs again when it changes.

## Files

| File | What it does |
|---|---|
| `_quarto.yml` | Title, list and order of chapters, format options |
| `index.qmd` | The home page |
| `chapters/` | One folder per chapter |
| `chapters/_template/` | A blank chapter to copy. It is not published |
| `custom.scss` | All styling. Colours are the variables at the top |
| `course.html` | Present mode, sidebar headings, completion dots, "Comfortable reading" switch |
| `assets/`, `data/`, `scripts/` | Images, datasets, and the modules that the examples import |
| `pyproject.toml`, `uv.lock` | The Python packages that the book needs |

## Organising chapters

Each chapter is a folder, and each section is a file in it, which becomes a page:

```
chapters/pandas/
  index.qmd               the chapter's first page: title, question and "In short" box
  what-is-pandas.qmd      3.1
  reading-data.qmd        3.2
  messy-data.qmd          3.3
```

The order is in `_quarto.yml`:

```yaml
    - part: chapters/pandas/index.qmd
      chapters:
        - chapters/pandas/what-is-pandas.qmd
        - chapters/pandas/reading-data.qmd
        - chapters/pandas/messy-data.qmd
```

| To | Do this |
|---|---|
| Reorder sections | Move their lines in `_quarto.yml` |
| Reorder chapters | Move the chapter's `part:` line together with its list |
| Add a section | Create a file in the folder and add its line |
| Add a chapter | Copy `chapters/_template/`, rename it, and add its `part:` and `chapters:` lines |
| Move a section to another chapter | Move its file, and its line |
| Hide a section | Delete its line; the file can stay |

Numbers, the menu and the list of sections on each chapter's first page are updated for you, so keep numbers out of file names.

To link to a section, give its title a label, such as `# Dealing with messy data {#sec-messy-data}`, and write `@sec-messy-data`, which becomes "Section 3.3". To link to a whole chapter, write `[Data visualisation](/chapters/visualisation/index.qmd)`. Put images in `assets/` and link to them as `/assets/name.png`. That way sections can be moved without breaking anything.

## Writing code

- ```` ```{python} ```` runs the code and shows its output. ```` ```{.python} ```` only shows it.
- Each page runs on its own, so import what you need and load the data on every page.
- If code fails, the book stops building. Add `#| error: true` to show an error on purpose.

## Writing a section

Start the file with a `#` title. Use `##` for subsections, which are numbered and listed in the menu, and `###` for minor headings, which aren't. Add `{.unnumbered}` to headings that shouldn't have a number.

| Box | Colour | Write it as |
|---|---|---|
| In short | Grey | `::: {.callout-tip .key-points title="In short"}` |
| Exercise | Blue | `::: {.callout-note .exercise title="Exercise"}` |
| Show answer | Yellow | `::: {.callout-caution collapse="true" title="Show answer"}` |
| Warning | Red | `::: {.callout-warning title="..."}` |
| Going deeper | Grey | `::: {.callout-note .deeper collapse="true" title="Going deeper: ..."}` |
| Information | Green | `::: {.callout-tip title="..."}` |

## Controlling the slides

In present mode, the opening of each page is one slide and each `##` heading starts another. A slide with more than 20 lines is split automatically, between paragraphs, list items, code and output. Long boxes and long code are split too, but tables stay whole. Each Exercise box starts a new slide. A picture counts as 10 lines. To change the limit, edit `MAX_LINES` in `course.html`. "Going deeper" and "Show answer" boxes are hidden. The button at the bottom right switches to full screen. Headings and text have the same size on every slide, in proportion to the window. If a slide is too full, its pictures shrink first, then its text. If the text gets too small, split the slide or leave something out.

| To | Write |
|---|---|
| Leave out some text | Wrap it in `::: no-slide` and `:::` |
| Leave out a few words | `[these words]{.no-slide}` |
| Leave out a whole section | `## Heading {.no-slide}` |
| Start a new slide | `::: slide-break` then `:::` on the next line |
| Add text that only shows on the slide | Wrap it in `::: slide-only` and `:::` |

The heading is repeated after a break. Put breaks between paragraphs, not inside a box or a list.

## To do

- Check `$primary` in `custom.scss` against the official Bristol red.
