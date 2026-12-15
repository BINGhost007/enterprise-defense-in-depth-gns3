# Building the four editions

Use Python 3 with Pillow, Inkscape 1.x, XeLaTeX with fontspec, TikZ, listings, booktabs, fancyhdr, hyperref and tabularx, and the Lato and DejaVu Sans fonts. A full TeX Live installation supplies the TeX dependencies.

From the repository root run

```sh
python3 report/build.py
```

Pass `FR` or `EN` to build one language in both editions. The script runs XeLaTeX multiple times for bookmarks and references. Output files are written directly to this folder. Local build products under `generated/` can be deleted and regenerated.

- [French chapters](src/chapitres/) and [English chapters](reproduction/chapters/) each have a single entry point and visual style.
- [Procedure sources](reproduction/procedures/) contain the English task index and six phase modules. Keep the index labels aligned if adding procedures.
- [Edition switch](editions.tex) selects the palette, vector variant and evidence path. The print covers use a white background.
- [Evidence](src/figures/) is shared. The build derives grayscale images from these sanitized crops. It converts the editable [SVG pairs](../assets/) to vector PDFs with outlined text for font portability.

Do not run the language entry points in isolation on a clean checkout. The build prepares their graphical dependencies first.
