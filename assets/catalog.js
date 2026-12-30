/* School Hub catalogue: the one hand-edited list of classes and chapters. */
(typeof window !== 'undefined' ? window : globalThis).CATALOG = (() => {
  const AC = ['sky', 'rose', 'leaf', 'plum', 'clay', 'sun'];
  const cls = (n, list, o) => ({ id: 'class-' + n, n, name: 'Class ' + n, ...o, chapters: list.map((x, i) => ({ id: `c${n}-${String(i + 1).padStart(2, '0')}`, n: x[0], title: x[1], sub: x[2], ac: x[3], seed: x[4], part: x[5], url: `class-${n}/${String(i + 1).padStart(2, '0')}-${x[1].normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/–/g, '-').toLowerCase().replace(/[’']/g, '').replace(/[^a-z0-9]+/g, '-').replace(/-$/, '')}.html` })) });
  return { classes: [
    cls(7, [
      [1, 'Large Numbers Around Us', 'Lakhs, crores and how to picture them', 'sky', 11, 'Part 1'],
      [2, 'Arithmetic Expressions', 'Terms, brackets and sums that read like sentences', 'rose', 12, 'Part 1'],
      [3, 'A Peek Beyond the Point', 'Tenths, hundredths and the decimal point', 'leaf', 13, 'Part 1'],
      [4, 'Expressions using Letter-Numbers', 'Letters that stand for numbers', 'plum', 14, 'Part 1'],
      [5, 'Parallel and Intersecting Lines', 'Angles made when lines meet, or never meet', 'clay', 15, 'Part 1'],
      [6, 'Number Play', 'Odd, even, magic squares and secret digits', 'sun', 16, 'Part 1'],
      [7, 'A Tale of Three Intersecting Lines', 'Building triangles and finding their angles', 'rose', 17, 'Part 1'],
      [8, 'Working with Fractions', 'Multiplying and dividing pieces of a whole', 'sky', 18, 'Part 1'],
      [1, 'Geometric Twins', 'Shapes that match exactly, and how to be sure', 'plum', 41, 'Part 2'],
      [2, 'Operations with Integers', 'Multiplying and dividing with negative numbers', 'clay', 42, 'Part 2'],
      [3, 'Finding Common Ground', 'Common factors, common multiples and where they meet', 'leaf', 43, 'Part 2'],
      [4, 'Another Peek Beyond the Point', 'Multiplying and dividing decimals', 'sky', 44, 'Part 2'],
      [5, 'Connecting the Dots', 'Averages, medians and graphs that tell a story', 'rose', 45, 'Part 2'],
      [6, 'Constructions and Tilings', 'Compass, ruler and patterns that fill a floor', 'sun', 46, 'Part 2'],
      [7, 'Finding the Unknown', 'Balancing equations to find a hidden number', 'plum', 47, 'Part 2'],
    ], { book: 'Ganita Prakash, Grade 7, Parts I and II' }),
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
    cls(9, [
      [1, 'Orienting Yourself: The Use of Coordinates', 'Two numbers that pin down any point', 'sky', 51, 'Part 1'],
      [2, 'Introduction to Linear Polynomials', 'Patterns that grow by the same step, and their straight lines', 'clay', 52, 'Part 1'],
      [3, 'The World of Numbers', 'From counting marks on bone to √2 and π', 'plum', 53, 'Part 1'],
      [4, 'Exploring Algebraic Identities', 'Tiles and squares that show why identities work', 'leaf', 54, 'Part 1'],
      [5, 'I’m Up and Down, and Round and Round', 'Circles, chords and the angles they make', 'sun', 55, 'Part 1'],
      [6, 'Measuring Space: Perimeter and Area', 'Arcs, sectors and Heron’s formula', 'rose', 56, 'Part 1'],
      [7, 'The Mathematics of Maybe: Introduction to Probability', 'Dice, coins, tree diagrams and measuring chance', 'sky', 57, 'Part 1'],
      [8, 'Predicting What Comes Next: Exploring Sequences and Progressions', 'Rules for patterns that add or multiply', 'clay', 58, 'Part 1'],
      [9, 'Propositions and their Converses', 'If X then Y. Is it true the other way round?', 'plum', 59, 'Part 2'],
      [10, 'How Quantities Combine: Understanding Data', 'Mixtures, weighted averages and stacked columns', 'leaf', 60, 'Part 2'],
      [11, 'The World of Algorithms', 'Step-by-step recipes, from adding to Euclid’s method', 'rose', 61, 'Part 2'],
      [12, 'Quadrilaterals', 'Parallelograms, midpoints and proofs', 'sky', 62, 'Part 2'],
      [13, 'Two Variables, One Line', 'Pairs of equations, slopes and where lines meet', 'sun', 63, 'Part 2'],
      [14, 'Math of Space: Surface Area and Volume', 'Boxes, cylinders, cones, pyramids and spheres', 'clay', 64, 'Part 2'],
    ], { book: 'Ganita Manjari, Grade 9, Parts I and II' }),
    { id: 'class-10', n: 10, name: 'Class 10', chapters: [], soon: 1 },
  ] };
})();
if (typeof module !== 'undefined') module.exports = globalThis.CATALOG;
