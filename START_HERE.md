# What can change while a measurement stays the same?

> **Prefer to click around instead of reading?** Try the live browser demos at **[thecosmicpattern.github.io/TheCosmicPattern](https://thecosmicpattern.github.io/TheCosmicPattern/)**.

---

Zero unexplained variance means perfect prediction. Zero force at one end of a string can accompany motion across its whole length. In each experiment, ask what else could give the same observation and what would distinguish those possibilities.

---

## 1. How can both programs come out ahead?

Imagine comparing two programs — **Program A** and **Program B** — across two groups: *Easy Cases* and *Hard Cases*.

- In **Easy Cases**, Program B has a higher success rate than Program A (**90%** vs. **85%**).
- In **Hard Cases**, Program B *also* has a higher success rate than Program A (**55%** vs. **50%**).

So Program B is better in **every single category**. Yet if Program A mostly handled Easy Cases and Program B mostly handled Hard Cases, the **combined overall average** can show Program A winning (**78%** vs. **62%**).

For 100 cases each, A handles 80 easy and 20 hard cases, recording 68 + 10 successes. B handles 20 easy and 80 hard cases, recording 18 + 44. Give both programs the same mix and B leads by five percentage points for every mix. This reversal is called **Simpson’s paradox**.

**Try it live:** Slide the group sizes in Demo 1 at **[thecosmicpattern.github.io/TheCosmicPattern](https://thecosmicpattern.github.io/TheCosmicPattern/#simpson)**.

---

## 2. Can all four signals coexist?

Three standardized signals have mutual correlation −0.20. A proposed target T has the same positive correlation with each. If its square is 0.256, any two signals leave 9/25 of T’s variance unexplained. Together the three would leave −7/25. A squared error cannot be negative. The three signals themselves are compatible.

Choose **Exact prediction** to change the square to 0.200. Any two now leave half the variance. All three leave exactly zero. T is a scaled sum of the signals.

**Try it live:** Drag the correlation slider in Demo 2 at **[thecosmicpattern.github.io/TheCosmicPattern](https://thecosmicpattern.github.io/TheCosmicPattern/#trio)**.

---

## 3. Why `No`, `Zero`, and `Missing` Are Not the Same Thing

[Send a pulse along a string](https://thecosmicpattern.github.io/TheCosmicPattern/#string). The force at the left end stays zero as the pulse travels away. A fixed far end sends the pulse back. A matched damper absorbs it. In the latter case even a perfect record at the left end agrees with a string at rest. The far end moved. [Which observations distinguish the releases?](https://github.com/TheCosmicPattern/exact-residuals/blob/main/docs/PROOFS_AND_PLAYBOOKS.md#can-the-return-distinguish-motion)

In many programming languages, databases, and spreadsheets, `False` and `0` are treated as equal — and missing answers are quietly filled in with `0` or blank text.

- Did **0 people** report a problem, or did **nobody collect data**?
- Did someone answer **No (`False`)**, or did they leave the question **blank**?
- In Python, `{False: "flag_off", 0: "count_zero"}` silently erases one of the two entries and leaves you with a 1-item table.

Keep the question, the conditions and whether a measurement took place. A type label alone cannot distinguish two genuine readings of zero. On the string, [allow the damper to heat up](https://github.com/TheCosmicPattern/dossiers/blob/main/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-if-the-motion-itself-changes-the-damping) and that same motion can break the silence.

---

## 4. Invisible Text Tricks & Silent Wrapping

Two words can look pixel-for-pixel identical on your screen while being completely different underneath:
- `math` (all Latin letters) vs. `mаth` (uses Cyrillic `а`, Unicode `U+0430`)
- Hidden zero-width spaces or directional control marks tucked inside pasted text

And inside computer hardware, fixed-size numbers quietly wrap around at the edges (in standard 8-bit arithmetic, taking the negative of `-128` wraps right back to `-128` unless you keep the carry bit).

Our tools — like [`mathlint`](https://github.com/TheCosmicPattern/mathlint) for text and [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals) / [`kernels`](https://github.com/TheCosmicPattern/kernels) for numbers — simply refuse to let those silent drops go unnoticed.

**Try it live:** Paste or click the look-alike words in Demo 3 at **[thecosmicpattern.github.io/TheCosmicPattern](https://thecosmicpattern.github.io/TheCosmicPattern/#twins)**.

---

## Where to Go Next

- **Play with the interactive demos (no installs):** [thecosmicpattern.github.io/TheCosmicPattern](https://thecosmicpattern.github.io/TheCosmicPattern/)
- **Want 16 short, runnable "things code quietly lies about" examples?** Read [`F1_16_LIES.md`](https://github.com/TheCosmicPattern/axioms/blob/main/shipping_pack/F1_16_LIES.md)
- **Want applied examples across science & engineering?** Browse [`dossiers`](https://github.com/TheCosmicPattern/dossiers)
- **Want the full research papers, Lean 4 formal proofs, and C99 kernels?** Head back to the main workshop index in [`README.md`](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/README.md)
