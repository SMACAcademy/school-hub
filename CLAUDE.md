# School Hub

Free maths site for Classes 7 to 10 (7 and 8 complete; 9 is listed, lessons not written), following NCERT *Ganita Prakash* (7, 8) and *Ganita Manjari* (9). Static, no framework. Live at https://smacacademy.github.io/school-hub/ (every push to `main` publishes through `.github/workflows/pages.yml`).

- `assets/catalog.js` classes and chapters (hand edited) · `content/<id>.js` one file for each chapter · `assets/core.js` markup, answer checking, kolam · `assets/toys.js` toy kit · `assets/chapter.js` chapter page · `assets/home.js` home page. Generated: `assets/index.js`, `class-*/*.html`, `sitemap.xml`, `pdf/`.
- **Writing or changing a chapter: read `tools/WRITING-GUIDE.md` first.** `content/c8-01.js` is the model.
- `py -3.10 tests/check.py <id>` must say ALL OK, then look at `tests/shots/<id>/`. `py -3.10 tools/build.py` rebuilds pages, `--pdf [ids]` also the PDFs. Build before every commit.
- `_inputs/` holds the source books. They are NCERT's: never commit or publish them, never copy their sentences or pictures.
- This repository is public. Never put names, schools, emails or other personal details of the children or the family in it. Commit with the GitHub no-reply address.
- Ids run on through both parts: Class 7 Part II chapter 1 is `c7-09`, Class 8 Part II chapter 1 is `c8-08`. Class 9 chapter numbers run on in the book too: Part II starts at chapter 9, `c9-09`. Class 10 comes later: add chapters in `assets/catalog.js`.
