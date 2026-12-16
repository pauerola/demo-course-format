# Data Science and Software Engineering in Python

A [Quarto book](https://quarto.org/docs/books/) by the Jean Golding Institute.

You need [Quarto](https://quarto.org/docs/get-started/) and [uv](https://docs.astral.sh/uv/). uv installs the Python packages the first time you run one of these:

- `uv run preview.py` to view the book while editing. Plain `quarto preview` works too, but doesn't refresh when you edit a section file
- `uv run quarto render` to build the book into `_book/`
- `uv run quarto publish gh-pages` to publish it

The first build runs all the code, which takes a few minutes and needs an internet connection to download two of the datasets. After that, a chapter's code only runs again when it changes.

## Files

| File | What it does |
|---|---|
| `_quarto.yml` | Title, list and order of chapters, format options |
| `index.qmd` | The home page |
| `chapters/` | One folder per chapter |
| `chapters/_template/` | A blank chapter to copy. It is not published |
| `custom.scss` | All styling. Colours are the variables at the top |
| `preview.py` | Live preview that also follows the section files |
| `course.html` | Present mode, sidebar headings, completion dots, "Comfortable reading" switch |
| `assets/`, `data/`, `scripts/` | Images, datasets, and the modules that the examples import |
| `pyproject.toml`, `uv.lock` | The Python packages that the book needs |

## Organising chapters

Each chapter is a folder. Its `index.qmd` has the title, question and "In short" box, then lists the section files in order:

```
chapters/pandas/
  index.qmd               title, opening, list of sections
  _what-is-pandas.qmd     ## section
  _reading-data.qmd       ## section
  _messy-data.qmd         ## section
```

| To | Do this |
|---|---|
| Reorder chapters | Move the lines under `chapters:` in `_quarto.yml` |
| Add a chapter | Copy `chapters/_template/`, rename it, and add its `index.qmd` to `_quarto.yml` |
| Reorder sections | Move the `{{< include ... >}}` lines in the chapter's `index.qmd` |
| Add a section | Create `_name.qmd` in the folder and add an `include` line, with a blank line either side |
| Move a section to another chapter | Move its file, and its `include` line |
| Hide a chapter or section | Delete its line; the file can stay |
| Turn a section into a subsection | Change its `##` to `###` |

Numbers are added by Quarto, so keep them out of file names. Section file names start with `_` so that Quarto doesn't publish them as separate pages. A short chapter can stay in a single `index.qmd`, like `credits`.

To link to a chapter, give its title a label, such as `# Machine learning {#sec-machine-learning}`, and write `@sec-machine-learning`. The number stays right when chapters move. Section files can be moved between chapters, but put any images in `assets/` and link to them as `/assets/name.png`, so the links keep working.

## Writing code

- ```` ```{python} ```` runs the code and shows its output. ```` ```{.python} ```` only shows it.
- All the sections of a chapter share the same Python session, so import what you need and load the data in each section. That way you can move it anywhere.
- If code fails, the book stops building. Add `#| error: true` to show an error on purpose.

## Writing a section

Start each chapter with a `#` title. Use `##` for sections and `###` for subsections; both are listed in the sidebar. Quarto adds the section numbers, so don't type them. Add `{.unnumbered}` to headings that shouldn't have one.

| Box | Colour | Write it as |
|---|---|---|
| In short | Grey | `::: {.callout-tip .key-points title="In short"}` |
| Exercise | Blue | `::: {.callout-note .exercise title="Exercise"}` |
| Show answer | Yellow | `::: {.callout-caution collapse="true" title="Show answer"}` |
| Warning | Red | `::: {.callout-warning title="..."}` |
| Going deeper | Grey | `::: {.callout-note .deeper collapse="true" title="Going deeper: ..."}` |
| Information | Green | `::: {.callout-tip title="..."}` |

## Controlling the slides

In present mode, the opening of each page is one slide and each `##` or `###` heading starts another. "Going deeper" and "Show answer" boxes are hidden. The button at the bottom right switches to full screen. Each slide is scaled to fill the window, so if the text gets too small, split the slide or leave something out.

| To | Write |
|---|---|
| Leave out some text | Wrap it in `::: no-slide` and `:::` |
| Leave out a few words | `[these words]{.no-slide}` |
| Leave out a whole section | `## Heading {.no-slide}`, which also leaves out its `###` subsections |
| Start a new slide | `::: slide-break` then `:::` on the next line |
| Add text that only shows on the slide | Wrap it in `::: slide-only` and `:::` |

The heading is repeated after a break. Put breaks between paragraphs, not inside a box or a list.

## To do

- Check `$primary` in `custom.scss` against the official Bristol red.
