# 12345.dance

*Oh He Is!* Integer sequences, danced.

An unofficial fan front end for the [OEIS®](https://oeis.org). Every sequence becomes a piece of music, a dancer and a background, each generated from the sequence's own structure. Every page links back to its OEIS entry.

## v0: the canonical canon

`index.html` is a single self-contained page (Web Audio + canvas, no dependencies). Open it in a browser and press **Play**.

The featured sequence is [A006054](https://oeis.org/A006054), which grows like σ = 2.2469796…, the long diagonal of the regular heptagon. You can compare it with [A006053](https://oeis.org/A006053) (ρ, the short diagonal) and [A000045](https://oeis.org/A000045) (Fibonacci, φ).

### Design rule: structure, not karaoke

Every musical device corresponds to a mathematical structure in the sequence. Plain value-to-note sonification is available only behind the **Raw mode** knob.

| Musical device | Mathematical structure |
| --- | --- |
| Canon voices at delays 1, 2, 3 (× unit), weighted by the coefficients; a negative coefficient gives an inverted voice | The linear recurrence: the harmony at each step is the combination that produces the next term |
| A dissonant inner voice that fades out, or never does | The Binet remainder from the conjugate roots: it resolves exactly when the growth constant is a Pisot number |
| Ground bass / kick | a(n) mod 2, a 7-step ostinato for the heptagon sequences (their polynomials are primitive over F₂) |
| Accents | a(n) mod 3 |
| Three-drum groove | The substitution word from the walk matrix (for example a→ab, b→abc, c→b for σ) |
| Melody | a(n) mod 7 (diatonic) by default; mod 12 and mod 5 are knobs |

### The dancer

The dance floor is the sequence's walk graph: spots are vertices, and loops are "hold" moves. Each routine is a uniformly random walk between the end spots, and the page shows its rank among all such walks. For A006054 with routine length 7 there are 56 routines, and 56 = A006054(7).

### The background

Nested star polygons (7-fold for the heptagon sequences, 5-fold for Fibonacci) inflate by the growth constant once per routine. The strip at the bottom shows a(n) mod 12 around the current term.

## Roadmap

- Live data for any A-number, with recurrence fitting
- More move families (Dyck paths, partitions, binary words) and backgrounds (quasicrystal tilings, Ulam spirals)
- A crab canon: A006053 played backward obeys A006054's recurrence
- Shareable clips
