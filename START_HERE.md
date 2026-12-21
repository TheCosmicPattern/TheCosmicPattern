# Start here — five concrete traps that turn into working proofs and C99 kernels

**Why do averages flip backwards, locally consistent sensors contradict each other, silent sensors hide moving boundaries, and look-alike strings corrupt code?** Each short scene below isolates one dropped piece of relational information — and links directly to the Lean 4 theorem, C99 kernel, or Python verifier built from it.

[Workshop overview & Headline Findings](README.md#headline-findings) · [Live interactive demos](https://thecosmicpattern.github.io/TheCosmicPattern/) · [Scene atlas](ATLAS.md) · [Research monograph](https://github.com/TheCosmicPattern/relational-distinction) · [Research inquiries](RESEARCH.md)

### What you will see in 5 minutes

| Scene | What breaks when information is dropped | Where this mechanism powers real proofs & code |
|---|---|---|
| [Delivery dispute](#which-parcel-went-where) | Complete pairwise logs leave **576** valid schedules (**144** per courier) — yet jointly rule out a 3-cycle with zero extra data. | [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals) (0-smearing cycle-syndrome graph fault isolation) |
| [1. Reversing averages](#1-how-can-both-programs-come-out-ahead) | Program B beats Program A in **every** category (`90%` vs `85%`, `55%` vs `50%`), yet A leads overall (`78%` vs `62%`). | [`benchmarks/real_world_audit.py`](https://github.com/TheCosmicPattern/exact-residuals/blob/main/benchmarks/real_world_audit.py) (UC Berkeley 1973 & Charig 1986) |
| [2. Impossible joint signals](#2-can-all-four-signals-coexist) | Any two sensors leave `+9/25` residual variance; all three together demand `−7/25` (impossible), generalizing to arbitrary size $k+1$. | [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) (147 zero-`sorry` Lean 4 theorems on joint compatibility) |
| [3. `No` vs `Zero` vs `Missing` & silent motion](#3-why-no-zero-and-missing-are-not-the-same-thing) | Python `{False: ..., 0: ...}` erases keys; a matched damper hides boundary motion behind an exact `0` force trace until heating breaks the silence at order `7` (`−27t⁷/5`). | [`axioms`](https://github.com/TheCosmicPattern/axioms/blob/main/shipping_pack/F1_16_LIES.md) (`16` executable traps) · [`dossiers`](https://github.com/TheCosmicPattern/dossiers/blob/main/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md) |
| [4. Invisible twins & wraparound](#4-invisible-text-tricks--silent-wrapping) | Latin `math` vs. Cyrillic `mаth` look identical; `−(-128)` stays `−128` in signed 8-bit arithmetic; spacing alone forces radix `3` and digits `2, 1, 2`. | [`mathlint`](https://github.com/TheCosmicPattern/mathlint) (PEP-3131 & `10⁹×` SI prefix audit) · [`kernels`](https://github.com/TheCosmicPattern/kernels) (exact C99 arithmetic & BF16 packing) |
| [5. Missing parts & shifted clocks](#can-the-missing-part-of-a-calculation-do-useful-work) | Five switches hide full parity from every 4-switch projection; doubling fluid frequency quadruples viscous decay at identical critical norm. | [`navier-stokes`](https://github.com/TheCosmicPattern/navier-stokes/blob/main/docs/analysis/trajectory_return.md) · [`axioms/residual_closure.md`](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md) |

In a [kitchen schedule](ATLAS.md#who-should-get-the-two-training-places), knowing who works with whom is enough to decide who needs training. Try relying on the same kind of pairwise information below.

## Which parcel went where?

Four couriers deliver to four lockers. Each courier visits each locker once and delivers one parcel of each type A, B, C, D. Each locker receives one of each type. Three logs survive. They list every courier with each locker, every courier with each type and every locker with each type, all exactly once.

**A parcel of type A at locker 2 was damaged. Can you tell who delivered it?** Compare these two possible dispatch sheets. Read across a row for one courier's deliveries to lockers 1, 2, 3 and 4.

| Courier | Sheet I | Sheet II |
|---|---|---|
| Ivy | A B C D | A B C D |
| Kai | B A D C | B C D A |
| Mia | C D A B | C D A B |
| Leo | D C B A | D A B C |

It could have been Kai or Leo. Across all possible sheets **each courier fits 144 times**. Blaming someone from the three logs would be unjustified. For this dispute, one receipt linking the locker, type and courier settles the question. Collecting another copy of any existing log buys nothing.

<details>
<summary>Why 576 sheets? And what can all 576 rule out?</summary>

There are 24 possible first rows. Match each locker to the locker where the second courier delivers the same type. No locker matches itself. The only possibilities are three ways of making two exchanges, or six ways of making a circuit of four. A circuit of three would force the fourth locker to match itself.

In Sheet I, the last two couriers can split C and D across lockers 1 and 2 in either order, independently of how they split A and B across 3 and 4. Four completions. In Sheet II, choosing Mia's first parcel forces the rest. For example C at 1 forces D at 2, A at 3 and B at 4. Two completions. Renaming the lockers and types covers every exchange and circuit. Thus $24(3\cdot4+6\cdot2)=576$. Renaming the couriers shares the disputed parcel equally among them.

**Here is a claim you can reject without finding the sheet.** The individual matches 1 to 2, 2 to 3 and 3 to 1 each appear in the records of some possible sheet. No single sheet admits all three. After two matches you are back at the same locker on exactly 288 sheets. On the other 288 you are elsewhere. [Check every sheet](tools/check_relational_returns.py).
</details>

The dispatch logs lost track of which three facts belonged to one delivery. A workload report can lose something simpler. If it records only the overall success rate, can you tell which program would do better on the same workload?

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

**Should you combine three calibration reports into a single prediction?** Three standardized signals have mutual correlation −0.20. A proposed target T has the same positive correlation with each. If that correlation squared is 0.256, any two signals leave 9/25 of T’s variance unexplained. Together the three would leave −7/25. A squared error cannot be negative. Check whether the reports came from the same conditions before trusting the combined model. The three signals themselves are compatible.

Choose **Exact prediction** to change the square to 0.200. Any two now leave half the variance. All three leave exactly zero. T is a scaled sum of the signals.

In the [card reports](ATLAS.md#which-addresses-can-change-together), every address can change while a sum and a difference stay fixed. Here, exact prediction fixes the target once the signals are known. [Try changing one sign](https://github.com/TheCosmicPattern/relational-distinction/blob/main/RESULTS.md#can-these-signals-share-one-recording) to see how a contradiction can disappear while every correlation magnitude stays fixed.

**Can the residuals reveal how many signals were tested?** With two uncorrelated predictors, propose a correlation of 0.8 between each and T. One leaves $1-0.8^2=9/25$ of the variance. Both would leave $1-2(0.8)^2=-7/25$. The same results now come from smaller sets.

Take any $k+1$ predictors with common correlation $r=(1-k)/(k^2+1)$ and equal positive target correlations with square $v=32/[25(k^2+1)]$. For $m$ of them the proposed linear prediction uses equal weights by permutation symmetry. The predictor matrix is positive definite since $1-r$ and $1+(m-1)r$ are positive. The squared covariance with their sum divided by its variance is $mv/(1+(m-1)r)$. Subtract this from one. At $m=k$ and $m=k+1$ we get the same two residuals for every positive integer $k$. One predictor alone leaves $1-v$, strictly increasing with $k$. [Try changing the count](https://thecosmicpattern.github.io/TheCosmicPattern/#countSlider).

**Try it live:** Drag the correlation slider in Demo 2 at **[thecosmicpattern.github.io/TheCosmicPattern](https://thecosmicpattern.github.io/TheCosmicPattern/#trio)**.

---

## 3. Why `No`, `Zero`, and `Missing` Are Not the Same Thing

A completed survey can record zero complaints. An empty survey file leaves open whether anyone collected responses. If the database writes `0` in both cases, the stored count alone cannot settle which happened.

- Did **0 people** report a problem, or did **nobody collect data**?
- Did someone answer **No (`False`)**, or did they leave the question **blank**?
- In Python, `{False: "flag_off", 0: "count_zero"}` silently erases one of the two entries and leaves you with a 1-item table.

**Try following the labels.** One rule exchanges `False` and the integer `0`. Another leaves both in place. List the destinations from each start. Each start has one missing destination and one extra, four differences in all. Compare the swaps again with both positions labelled zero. The destinations now agree. Remove just one departure and the distinction returns, even though the only label is still zero. [See the proof and the corrected comparison](https://github.com/TheCosmicPattern/exact-residuals/blob/f45f9a143762d13cc7849c3ef17473fadb14a85d/docs/PROOFS_AND_PLAYBOOKS.md#L83-L93).

### What can a measured zero tell you about motion?

Suppose you know the instrument worked and really measured zero force. Could the far end of a string still have moved? [Send a pulse along the string](https://thecosmicpattern.github.io/TheCosmicPattern/#string). The force at the left end stays zero as the pulse travels away. A fixed far end sends the pulse back. A matched damper absorbs it. With the matched damper, even a perfect force record at the left end agrees with rest while the far end moves. [Compare the two releases](https://github.com/TheCosmicPattern/exact-residuals/blob/main/docs/PROOFS_AND_PLAYBOOKS.md#can-the-return-distinguish-motion).

Now [allow the damper to heat up](https://github.com/TheCosmicPattern/dossiers/blob/main/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-if-the-motion-itself-changes-the-damping). Its damping changes during motion, so a contact that initially absorbs the pulse can later produce an echo. How early can the force record distinguish motion from rest?

### Can every derivative vanish and the support still move?

In the [heating experiment](https://thecosmicpattern.github.io/TheCosmicPattern/#string) the echo first appears at order seven. Here is a different incoming wave under the same contact law. In scaled units take the support velocity $V(t)=0$ through time zero and $V(t)=\exp(-1/t^2)$ for $t>0$. Set

$$D(t)=\exp\left(\int_0^t V(s)^2\,ds\right),\qquad A=(1+D)V,\qquad B=(1-D)V.$$

This supplies the incoming wave $A$ and echo $B$ together. The heating rate is $DV^2$. Every derivative of $V$ vanishes at zero because the exponential decays faster than every power of $t$. The product rule gives the same result for both waves. At **every positive time** the damping $D$ exceeds one, so the echo is negative. Even all derivatives at one instant agree with rest. No positive interval of the exact echo does.

The polynomial calculation can stop at its degree. Smoothness alone gives no such stopping rule. What can a detector distinguish over $[0,T]$? Here $|B|$ increases. If errors can vary freely within $\pm\epsilon$, motion and rest have disjoint records exactly when $|B(T)|>2\epsilon$. Otherwise the record $B/2$ fits both. With only an unknown constant offset, subtracting the initial reading exposes motion at every positive time.

The instrument can change the order you see. A detector averaging the preceding $w$ seconds, quiet before release, reports $\int_0^t B(s)\,ds/w$ for $0<t<w$. In the pulse experiment $B(t)\sim-27t^7/5$, so the detector starts at $-27t^8/(40w)$. For the smooth example it still starts flat to every order. Apply the error test to the actual detector output.

Even exact **power** can miss a contradiction. Compare the signed echoes $1/2-t$ and $|1/2-t|$. At a thermal match at $1/2$, one allows continuous motion while the other demands an instant reversal. [Which initial heats permit the recorded motion?](https://github.com/TheCosmicPattern/dossiers/blob/main/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#which-initial-heats-permit-the-recorded-motion)

### Can a later return reveal the direction?

[Three pulses lasting 4, 9 and 1 time units](https://github.com/TheCosmicPattern/dossiers/blob/main/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-can-move-inside-a-gap-in-the-signed-record) leave the support where it started. The strings still carry waves. Each returns after its own round trip. Reversing the whole release reverses every wave and preserves the heating. Reversing selected contributions can change the heat when they meet.

For strings with impedances $Z_i$, the shared velocity is $\sum Z_i A_i/(D+\sum Z_i)$. At equal heat, reversing any selection preserves the heating rate exactly when the weighted incoming sum on that selection **or on its remainder** vanishes. Indeed the change in the squared numerator is minus four times the product of those sums. With impedances $1,2,3$ and arrivals $2,-1,1$, reversing the first two together leaves the numerator at $3$. Reversing just the first changes it to $-1$ and cuts the heating rate to one ninth.

For any finite superposition of releases, keep the initial heat positive and the same. Temporarily fix the actual damping history. Propagation, force balance and fixed-end returns are then linear. At each instant each release contributes a weighted sum across **all** branches. A chosen reversal preserves the entire heat history exactly when the product above vanishes throughout. Necessity follows by using the common history. For sufficiency the recombined waves satisfy the heating equation with that same history.

Thus **every** independent choice of signs works precisely when at most one release has a nonzero weighted sum at each instant. To see necessity, try each reversal individually. Each nonzero sum must equal the total, which is impossible for several nonzero sums. Many branches can still be active within each cancellation.

**Can the heat agree again?** Write $d=D/\sum Z_i$ and let $A,B$ be the impedance-weighted means of the incoming and outgoing waves. Since $A=(1+d)V$, $B=(1-d)V$ and $\dot d=dV^2$, differentiation gives

$$\frac{d}{dt}\left(\log d+\frac{d^2}{2}\pm2d\right)=(1\pm d)^2 V^2.$$

Both functions of positive $d$ are strictly increasing. With common initial heat and impedances, equal final heat is equivalent to equal integrals of $A^2$, and equally to equal integrals of $B^2$. Take $A=t^2(1-t)$ or $t(1-t)^2$ on the unit interval. Halfway through, the accumulated squares are $29/13440$ and $99/13440$. By the end both reach $1/105$. Both supports finish at rest. The same heat and velocity at that instant leave the intervening motion open.

**The final positions differ.** Start together at $d=1$. Write $z=d-1$ and $w(t)=\frac14\int_0^t A^2$. The incoming identity gives $4(w-z)=\int_0^z s^2/(1+s)\,ds$, so $0\le w-z\le w^3/12$ and $w\le1/420$. Replacing $1/(2+z)$ by $1/2-w/4+w^2/8$ costs at most $w^3/48$ for changing $z$ to $w$ and $w^3/16$ for truncation.

Integrating $A(1/2-w/4+w^2/8)$ for the first wave minus the second gives $839/279417600$. Each wave has integral $1/12$, so the error in the difference is at most $1/(72\cdot420^3)$. The first support travels over three millionths of a length unit farther. The time at which the energy arrives matters even after the heat agrees.

---

## 4. Invisible Text Tricks & Silent Wrapping

Two words can look pixel-for-pixel identical on your screen while being completely different underneath:
- `math` (all Latin letters) vs. `mаth` (uses Cyrillic `а`, Unicode `U+0430`)
- Hidden zero-width spaces or directional control marks tucked inside pasted text

Try the look-alike words in [Demo 3](https://thecosmicpattern.github.io/TheCosmicPattern/#twins), or inspect the [source checks in mathlint](https://github.com/TheCosmicPattern/mathlint/blob/main/mathlint.py). Knowing the spelling settles which alphabet was used. Even a complete list of spellings can leave [two occurrences of the same letter indistinguishable](https://github.com/TheCosmicPattern/dossiers/blob/main/CONCEPTS/SCENE_DOSSIER.md#when-can-a-redundant-observation-become-essential).

Not every consequential space is invisible. Three hidden digits give 9 when only the first gap is joined, and 7 when only the last gap is joined. Their difference 2 permits just radices 2 and 3; radix 2 cannot produce 9. In radix 3 the two readings force digits 2, 1, 2. No all-spaced or all-joined reading was needed. [The full spacing theorem](https://github.com/TheCosmicPattern/dossiers/blob/main/OPERATORS/OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md#can-irregular-spacing-observations-discern-the-radix-itself) calculates all admissible digit assignments for arbitrary recorded arrangements; if every sum agrees, all sufficiently large radices remain possible. The spaces and marks together determine which conclusions are available.

### When can the calculation itself hide a change?

Read the digits of `−128` exactly and negate the value in signed eight-bit arithmetic with modular wraparound. The result still reads `−128`. The mathematical answer `+128` exceeds the largest signed value, `+127`. Widen before negating to retain the answer, or record signed overflow to detect the exception. [Exact Residuals](https://github.com/TheCosmicPattern/exact-residuals) and [Kernels](https://github.com/TheCosmicPattern/kernels) cover the arithmetic.

---

## Can the missing part of a calculation do useful work?

Five switches control a light. Flipping any one switch changes the light. Knowing its state leaves 16 possible switch settings. Knowing any four switch settings still leaves both light states possible. What is missing depends on the question you want to answer. [Check the switch argument for any number of switches](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#source-arity-and-retained-return).

In a fluid simulation you can ask a question the light alone cannot answer. **How much could the omitted detail change the calculation?** A simulation follows finitely many frequencies. Even when each packet solves its own equation exactly, interactions between packets can produce frequencies outside that selection. Substituting the computed flow into the full equation reveals those missing terms. When their contribution fits the paper’s error bound, the same estimate covers every larger cutoff. The paper gives examples with arbitrarily many separated packets, each with its own nonlinear motion.

### Can a measurement stay the same while its clock changes?

Double a frequency and its viscous decay rate quadruples. Two flows can therefore have exactly the same critical Fourier norm and different decay rates. The paper constructs a regular flow by reversibly exchanging normalized Fourier coefficients of smooth initial data. Undoing the exchange restores the data, but the exchanged frequencies evolved at different rates. Regularity of the constructed flow leaves regularity of the original flow unsettled. For the original flow, a separate estimate bounds the variation of two weighted quantities by tracking the changing enstrophy, a measure of the strength of rotation. [Read the hypotheses and proofs](https://github.com/TheCosmicPattern/navier-stokes/blob/main/docs/analysis/trajectory_return.md#5-multiplicity-of-scenes-return-without-a-small-amplitude-assumption).

You can see the distinction between an endpoint and its history in ordinary division. Dividing 17 successively by 2 and 3, or by 3 and 2, leaves the same final quotient of 2. The first remainders are 1 and 2. The atlas also shows how a changing width affects the apparent displacement along an integer trajectory. [Compare the worked examples](ATLAS.md#when-the-missing-relation-becomes-the-next-calculation).

## Where to Go Next

Each trap above is a small window into a larger verified library:

- **See all 12 verified breakthroughs at a glance:** [Headline Findings in `README.md`](README.md#headline-findings)
- **Play with all 5 interactive demos in your browser (zero install):** [thecosmicpattern.github.io/TheCosmicPattern](https://thecosmicpattern.github.io/TheCosmicPattern/)
- **Run 16 executable "things code quietly lies about" traps:** [`axioms/shipping_pack/F1_16_LIES.md`](https://github.com/TheCosmicPattern/axioms/blob/main/shipping_pack/F1_16_LIES.md)
- **Inspect real-checkpoint C99 ML/numerical headers (`47.29%` argmax skip, `13.0122` bpw lossless BF16, exact dot products):** [`kernels`](https://github.com/TheCosmicPattern/kernels)
- **Explore 19 zero-dependency scientific demonstrators & 10 benchmarks:** [`dossiers`](https://github.com/TheCosmicPattern/dossiers)
- **Audit real datasets, graphs, and integer lattices with zero external dependencies:** [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals)
- **Read the formal 147-theorem Lean 4 monograph & 8 connected papers:** [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) ([reviewer's guide to the eight vignettes](https://github.com/TheCosmicPattern/relational-distinction/blob/main/FOR_REVIEWERS.md#how-the-eight-vignettes-connect))
- **Follow the shared structural question and open scale-crossing boundaries:** [Where to check any claim](ATLAS.md#where-can-i-check-a-claim) · [Where arguments still cross scales](ATLAS.md#where-does-the-argument-still-have-to-cross-scales)
