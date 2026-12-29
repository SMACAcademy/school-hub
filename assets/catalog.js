/* School Hub catalogue: the one hand-edited list of classes and chapters. */
(typeof window !== 'undefined' ? window : globalThis).CATALOG = (() => {
  const AC = ['sky', 'rose', 'leaf', 'plum', 'clay', 'sun'];
  const cls = (n, list, o) => ({ id: 'class-' + n, n, name: 'Class ' + n, ...o, chapters: list.map((x, i) => ({ id: `c${n}-${String(i + 1).padStart(2, '0')}`, n: x[0], title: x[1], sub: x[2], ac: x[3], seed: x[4], part: x[5], url: `class-${n}/${String(i + 1).padStart(2, '0')}-${x[1].normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/–/g, '-').toLowerCase().replace(/[’']/g, '').replace(/[^a-z0-9]+/g, '-').replace(/-$/, '')}.html` })) });
  return { classes: [
    cls(7, [
      [1, 'Large Numbers Around Us', 'Lakhs, crores and how to picture them', 'sky', 11],
      [2, 'Arithmetic Expressions', 'Terms, brackets and sums that read like sentences', 'rose', 12],
      [3, 'A Peek Beyond the Point', 'Tenths, hundredths and the decimal point', 'leaf', 13],
      [4, 'Expressions using Letter-Numbers', 'Letters that stand for numbers', 'plum', 14],
      [5, 'Parallel and Intersecting Lines', 'Angles made when lines meet, or never meet', 'clay', 15],
      [6, 'Number Play', 'Odd, even, magic squares and secret digits', 'sun', 16],
      [7, 'A Tale of Three Intersecting Lines', 'Building triangles and finding their angles', 'rose', 17],
      [8, 'Working with Fractions', 'Multiplying and dividing pieces of a whole', 'sky', 18],
    ], { book: 'Ganita Prakash, Grade 7, Part I' }),
    cls(8, [
      [1, 'A Square and a Cube', 'Squares, cubes and the numbers hiding inside them', 'sky', 21, 'Part 1'],
      [2, 'Power Play', 'Numbers that grow, and shrink, very fast', 'clay', 22, 'Part 1'],
      [3, 'A Story of Numbers', 'How people learnt to write numbers down', 'plum', 23, 'Part 1'],
      [4, 'Quadrilaterals', 'Four sides, many families', 'leaf', 24, 'Part 1'],
      [5, 'Number Play', 'Divisibility, remainders and digit detectives', 'sun', 25, 'Part 1'],
      [6, 'We Distribute, Yet Things Multiply', 'Multiplying brackets and seeing why it works', 'rose', 26, 'Part 1'],
      [7, 'Proportional Reasoning 1', 'Ratios, scaling and fair sharing', 'sky', 27, 'Part 1'],
      [1, 'Fractions in Disguise', 'Percentages, profit, discount and growth', 'leaf', 28, 'Part 2'],
      [2, 'The Baudhāyana–Pythagoras Theorem', 'Three squares on one right triangle', 'clay', 29, 'Part 2'],
      [3, 'Proportional Reasoning 2', 'Maps, pie charts and things that shrink as others grow', 'plum', 30, 'Part 2'],
      [4, 'Exploring Some Geometric Themes', 'Fractals, solids, nets and views', 'sky', 31, 'Part 2'],
      [5, 'Tales by Dots and Lines', 'Averages, dot plots and line graphs', 'rose', 32, 'Part 2'],
      [6, 'Algebra Play', 'Number tricks and why they always work', 'sun', 33, 'Part 2'],
      [7, 'Area', 'From rectangles to every polygon', 'leaf', 34, 'Part 2'],
    ], { book: 'Ganita Prakash, Grade 8, Parts I and II' }),
    { id: 'class-9', n: 9, name: 'Class 9', chapters: [], soon: 1 }, { id: 'class-10', n: 10, name: 'Class 10', chapters: [], soon: 1 },
  ] };
})();
if (typeof module !== 'undefined') module.exports = globalThis.CATALOG;
