# Writing a School Hub chapter

You write three things for a chapter `<id>` (for example `c8-02`):

1. `content/<id>.js`: everything the page shows. **`content/c8-01.js` is the model. Read all of it first** and copy its shape and standard.
2. `tests/verify/<id>.py`: `solve(k, p)` that recomputes the answer of every practice question **independently** in Python (see `tests/verify/c8-01.py`).
3. Nothing else. Do not edit `assets/`, `tools/`, other chapters or generated pages. Do not run `tools/build.py` or git. If the engine lacks something, work round it inside your file and mention it in your report.

Reader: a curious 12 or 13 year old who may find maths hard, often on a phone, reading alone. They must *see* why before they are told the rule.

## Before writing

- Read the whole book chapter. Text: `_inputs/ncert-7-1/gegp1NN.txt`, `_inputs/ncert-7-2/gegp2NN.txt`, `_inputs/ncert-8-1/hegp1NN.txt`, `_inputs/ncert-8-2/hegp2NN.txt` (page marks inside). The text **loses powers, fractions, tables and figures**, so also look at the pages: `python -I -c "import fitz; ..."` → `get_pixmap(dpi=80)`, tile 2 to 4 pages in one image in your scratch folder, zoom in with a `clip` where a figure or fraction matters. Read every page that has a question, figure or answer on it.
- The last pages of the PDF print the official answers. Compare each of your answers with them. If the book is wrong, give the right answer and explain in `note`.
- List every question: each *Figure it Out*, *Try This*, *Math Talk*, in-text “?” question, project and puzzle. All of them must appear in Book answers.

## Rules

- **Correct first.** Work out every number with Python or node, never in your head. A wrong answer is worse than a missing toy.
- Never copy the book's sentences or stories. Tell the question in your own short words, keep the book's numbers, names of parts and question numbering. No book pictures: redraw with the kit.
- Plain English, short sentences, one idea in each. Everyday Indian things: ₹, autos, cricket, dosa, rangoli, trains. Say “you”. Explain a new word the first time. No em dashes, no exclamation-mark cheering, no “simply” or “just”.
- Indian commas are added for you to every whole number of 4 or more digits, in text, maths and drawings given as numbers. Years written “in 1918”, “born 1887”, “499 CE” stay bare; wrap any other bare number (year ranges, digit strings, clock times) as `<span class="nb">1887</span>`. In `S.text` strings and for numbers with decimals use `IN(n)`. `H.INT(n)` gives international commas.
- No real people's private details, no links to other sites.

## The data

```js
(() => { const { IN, fr, mix, gcd, lcm, primes, factors } = H;
CH({ id:'c8-02', title:'…', sub:'…',           // same title and sub as assets/catalog.js
  learn:[ … ], skills:[ … ], games:[ … ], quiz:[ … ], cards:[ … ], sheet:[ … ], book:[ … ] }); })();
```

**learn**: 8 to 13 ideas that cover *everything* the chapter teaches, in the book's order. Each:
`{ id, t, see, toy, rule, ruleT?, more?, ex?, trap?, fun?, funT?, check }`
- `see` (html) a short puzzle or scene that makes them want to touch the toy. 2 to 4 short paragraphs. No rule yet.
- `toy` `{t, how, goals:[{t, ok:state=>bool, how?}], notice, make(T)}`. `notice` is the discovery, hidden until opened. Every idea has a toy (one may go without). Two toys: `toy:[{…},{…}]`.
- `rule` the big idea: 1 to 3 short paragraphs or bullets. `more` extra explanation, tables, second method, a proof told simply.
- `ex` worked examples `{q, s:[step | {s, why, fig}], a, fig}`. One small move in each step. Put the reason in `why`. Give at least one example for each kind of question the book asks.
- `trap` the usual mistake, and why it is wrong. `fun` a short true fact or bit of history (from the book, or one you are certain of).
- `check` 1 to 3 questions `{q, o:[right, wrong, wrong, wrong], a:0, why, hint}`. Wrong options are real mistakes. The page shuffles them (`keep:true` keeps the order).

**skills**: 6 to 9 practice generators `{id, t, concept:<learn id>, gen(r, l)}`. `l` is 0 easy, 1 medium, 2 hard. Return
`{ k:'kind', p:{numbers}, q, ans, hint, steps:[…], slips?:[[wrongNumber,'what went wrong'],…], fig? }` or `null` to try again.
- `r()` 0..1, `r.int(a,b)`, `r.pick(list)`, `r.shuffle`, `r.sample(list,n)`. Never use Math.random.
- `k` and `p` must hold everything `solve(k, p)` needs. At least 12 different questions a level where the topic allows (8 is the minimum). Vary the wording and setting. `steps` must teach with *this* question's numbers.
- Answers: `{n:36, u:'cm²'}` number (accepts 3/4, 1 1/2, 0.75, commas, ₹, units) with `tol` if rounded, `low:1` if simplest form is asked, `show:'$2//3$'` when the decimal does not end or you want it shown as a fraction · `{o:[right,…], i:0}` options · `{x:'3n+2', open:1}` expression · `{l:[2,3,5], ordered:1}` list · `{r:[2,3]}` ratio in simplest form · `{t:['yes','y']}` words (prefer options).
- `solve` returns the number, the right option's text (or the value shown in it, or `True` after asserting that the option in `p` is right and the others are wrong), a list for `l` and `r`, or a Python function of the letters for `x`.

**games**: 3, at least two types. `rush` `make(r,n)→{q,o:[right,wrong…],why}` (short, answered in 5 seconds) · `pairs` `make(r)→[[a,b]×6]` (short texts, all 12 different) · `bins` `{bins:[…], make(r)→[[text,binIndex,why]…]}` 8 or more · `order` `make(r)→{q,items:[[text,value]…],why}`.
**quiz**: 18 to 24 `{q,o,a:0,why,fig?}`, mixed difficulty, some with figures. **cards**: 14 to 20 `[front, back]`, short.
**sheet**: 8 to 12 blocks `{t, b, c:'sky|rose|leaf|sun|plum|clay', w:1 for full width}`. The whole chapter for revision the night before a test: rules, formulas, small pictures, one tiny example each, mistakes to avoid. It always prints on **one A4 page**: the engine sizes the text to fit, and the checker complains if that makes it too small to read.
**book**: blocks in book order `{h:'Figure it Out', id:'fio-1', pg:'page 10', items:[{n:'1 (i)', q, s:[steps], a, fig?, note?}]}`. In-text questions go in blocks such as “Questions inside the chapter”, numbered `p12`, `p12b`. Page numbers are the ones **printed** on the page. Give full steps, not only answers. For open questions give one good sample answer and say that others are possible. If a question asks for a drawing, draw it with `fig`.

## Maths markup (works in every text)

`$…$` is maths: `a//b` fraction, with `{…}` for longer parts: `${x+1}//{2y}$`, `${x^2}//4$` · `^2`, `^{n+1}`, `_1` · `√{16}`, `∛{8}` · `*` becomes ×, `-` becomes − · `"cm"` upright words · letters are set in italics. `//` works only inside `$…$`. Outside: `**bold**`, `___` a blank, `<p> <ul> <b> <table>` (wrap wide tables in `<div class="tb">`, centred cells `tb c`). Use `$n$` for every variable, also in running text. `fr(6,8)` → simplest fraction, `mix(7,2)` → mixed number, both already wrapped in `$`.
A template string that starts a line with `$` needs care: `` `$${a}//${b}$` ``.

## Toy kit

`make(T)` builds the toy: `const S = T.svg(480, 360, {label:'…'}), C = T.C;` then controls, then a `draw()` that does `S.clear()`, draws, updates the readouts and calls `T.state({…})`. Goals are tried on each `T.state`. Call `draw()` once at the end.
- **Controls** (each has `.val` and `.set(v, quiet)`): `T.slider({label,min,max,step,val,fmt,on})`, `T.step({label,min,max,val,on})` (− 5 +), `T.pick({label,opts:[[value,'Label']…],val,on})`, `T.row(T.btn('Text', fn, 'line')…)`, `T.film({secs, draw:t=>…, steps:['caption 1',…], end})` play, pause and scrub with t from 0 to 1. `T.tween(ms, k=>…, done)` for a short move. `T.under(…)` puts things under the picture.
- **Readouts** in the side panel: `T.big()` one large line, `T.out()` text. Each returns a function that sets the html.
- `T.r` random numbers. `T.alive()` must be checked in every timer or loop. `H.calm()` is true when the reader wants no motion.
- **Drawing** on S: `rect(x,y,w,h,o)`, `circle(x,y,r,o)`, `line`, `path(d,o)`, `poly(points,o)` (`open:1` for a line), `arrow`, `text(x,y,s,{size,b,fill,at:'s|m|e',halo:1})` (supports `x^2`, `a_1`), `frac(x,y,a,b)`, `grid(step)`, `g()`. Options: `fill, stroke, w, dash, op, r`, and `on:fn, id:'k1', title:'…'` to make a shape tappable.
- `S.handle('A', x, y, {on:(x,y)=>…, step, label, text, fill, end})` a dot to drag, also with arrow keys. Give the current x, y on every redraw. Snap inside `on`.
- `S.numline({x0,x1,y,min,max,step,minor,label})` → `{x(v), v(x)}`, `S.angle(x,y,r,a0,a1,{t:'60°',fill})` (degrees, anticlockwise from east; draws a square corner at 90°), `S.bar(x,y,w,h,[{n,t,fill}])` bar model, `S.pie(x,y,r,n,k)`, `S.iso(ox,oy,u).cube(x,y,z,{c:'sky'})` isometric cubes.
- **Colours** only from C: `C.sky C.rose C.leaf C.sun C.plum C.clay`, soft tints `C.skys …`, readable text tints `C.skyt …`, `C.ink C.ink2 C.ink3 C.line C.card C.ground C.ac`. Dark mode then works by itself. Text on a solid colour: `C.card`; on `C.sun`: `'#1c1a4a'`. One colour keeps one meaning through a toy.
- Static pictures anywhere: `fig(w, h, (S, C) => {…}, 'caption', maxWidth)`. In the sheet, quiz and book use functions or call it directly, both work.

**A good toy**: the child changes something and *sees the mathematics change*. Things grow, split, slide, fold, balance, line up. It shows quantities as pictures (tiles, bars, number lines, angles, dots), not a calculator with boxes of text. Big shapes, few words, stage 480 wide and 260 to 440 high, no label under size 16 in a 480-wide stage, nothing cut off or overlapping at the smallest and largest settings. A wrong try gives a useful picture, not only “no”. Goals are small challenges that need thinking. Vary the toys: across the chapter use dragging, films, building, tapping, and at least one surprise.

**Goal recipes.** The checker plays at random. For each goal it does not reach it needs a recipe that does: `how:[['set','Label',value], ['press','Button text'], ['drag','handleId',x,y], ['tap','shapeId'], ['film',0.8], ['wait',ms]]`. Label and text may be the first few letters. Goals that depend on a random puzzle should start from a fixed first puzzle.

## Checking

`py -3.10 tests/check.py <id>` (about 30 seconds; it waits for its turn if others are checking). `--data` checks only the data and the answers (2 seconds): use it while writing. It must end with **ALL OK**.
Then **look** at the pictures in `tests/shots/<id>/`: every toy (`<idea>_1280.png`, `<idea>_1280_played.png`, `<idea>_390.png`), `_book_*`, `_sheet_print.png`, `_practice-*`, `_game*`. Tile several into one image to save time. The checker cannot see that a drawing is ugly, wrong, half empty or misleading. You can. Fix and look again until you would be proud to show each toy to a child.
Last, read your chapter once as the child: is every answer right, every sentence clear, every book question there?

Report in under 200 words: numbers of ideas, toys, skills and book answers; every slip you found in the book (page, question, what is right); anything unfinished or doubtful.
