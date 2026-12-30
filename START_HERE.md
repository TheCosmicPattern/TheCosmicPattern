# Start here — what can change while a measurement stays the same?

**A parcel turns up damaged. You have a record of every visit, every parcel each courier carried and everything that went into each locker. Whose receipt should you ask for?**

In a [kitchen schedule](ATLAS.md#who-should-get-the-two-training-places), knowing who works with whom settles who needs training. Try the same kind of evidence here. A pencil and the table below are enough.

<a id="five-minute-map-across-scenes"></a>

Prefer a different puzzle? [Make a winner lose](#1-how-can-both-programs-come-out-ahead) · [Find the impossible recording](#2-can-all-four-signals-coexist) · [Listen for motion in silence](#what-can-a-measured-zero-tell-you-about-motion) · [Spot the other alphabet](#4-invisible-text-tricks--silent-wrapping) · [Choose a clock](#can-a-remainder-hide-a-whole-turn)

## Which parcel went where?

Four couriers deliver to four lockers. Each courier visits each locker once and delivers one parcel of each type A, B, C, D. Each locker receives one of each type. Three logs survive. They list every courier with each locker, every courier with each type and every locker with each type, all exactly once.

**A parcel of type A at locker 2 was damaged. Can you tell who delivered it?** Compare these two possible dispatch sheets. Read across a row for one courier's deliveries to lockers 1, 2, 3 and 4.

| Courier | Sheet I | Sheet II |
|---|---|---|
| Ivy | A B C D | A B C D |
| Kai | B A D C | B C D A |
| Mia | C D A B | C D A B |
| Leo | D C B A | D A B C |

Kai delivered A2 in Sheet I and Leo in Sheet II. Across all possible sheets **each courier fits 144 times**. Another copy of a log would still leave all four in contention. The receipt for A2 would settle who delivered it.

<details>
<summary>Why 576 sheets? And what can all 576 rule out?</summary>

There are 24 possible first rows. Match each locker to the locker where the second courier delivers the same type. No locker matches itself. The only possibilities are three ways of making two exchanges, or six ways of making a circuit of four. A circuit of three would force the fourth locker to match itself.

In Sheet I, the last two couriers can split C and D across lockers 1 and 2 in either order, independently of how they split A and B across 3 and 4. Four completions. In Sheet II, choosing Mia's first parcel forces the rest. For example C at 1 forces D at 2, A at 3 and B at 4. Two completions. Renaming the lockers and types covers every exchange and circuit. Thus $24(3\cdot4+6\cdot2)=576$. Renaming the couriers shares the disputed parcel equally among them.

**Here is a claim you can reject without finding the sheet.** The individual matches 1 to 2, 2 to 3 and 3 to 1 each appear in the records of some possible sheet. No single sheet admits all three. After two matches you are back at the same locker on exactly 288 sheets. On the other 288 you are elsewhere. [Check every sheet](tools/check_relational_returns.py).
</details>

### What can the other deliveries tell us?

Suppose the receipts for **all type A parcels and all visits to locker 2** are sealed. B3 means the receipt for type B at locker 3. It names the courier. Nine receipts are still available.

**Open B1, B3 and C4.** In Sheet I you get Kai, Leo, Kai. Now a dispatcher can fetch three more. Which three? Try this rule on both sheets before reading on.

| Who signed C4? | Open next |
|---|---|
| Same as B1 | B4 C1 D3 |
| Same as B3 | B4 C3 D1 |
| Neither | C1 C3 D4 |

<details>
<summary>Who delivered A2? What if the dispatcher's message is late?</summary>

On Sheet I you get Mia, Mia, Kai. Kai already took B to 1, D to 3 and C to 4. **Kai must have taken A to 2.** You still cannot tell whether Ivy or Leo took A to 1. On Sheet II the first batch is Kai, Leo, Leo. The second gives Mia, Ivy, Leo. Leo took D to 1, B to 3 and C to 4. **Leo took A to 2.** Neither conclusion tells us who damaged it.

Try **ABCD / BDAC / CADB / DCBA** in the same courier order. The first three answers agree with Sheet I. Treat silence as “neither” and both sheets give Mia, Ivy, Ivy next. But here **Mia** took A to 2. The intended batch would have separated the sheets at D3. Even a perfectly reliable message can arrive too late to choose that receipt.

Across [all 576 sheets](tools/check_relational_returns.py), six replies leave 288 records with one possible sheet and 144 with two. Every record fixes the courier at A2. To check, retain the sheets that agree with *all six* replies, including the names the first desk kept. Only the choice of row in the table has to reach the dispatcher.

</details>

**Choose once, before any replies.** The original sheets differ at just C4 among the nine available receipts. Rename B, C, D and lockers 1, 3, 4. Any omitted receipt can be the decisive one. All nine suffice even if the addresses rub off. Count signatures. Each courier started with four. Sealing type A and locker 2 removes two from everyone except the courier at A2, who loses just one.

What if you need the **whole sheet**? Open B3, B4 and C1, D1. Each pair names two different people, neither of them the person at B1. So at least one name must occur in both pairs. The dispatcher needs just one bit.

| Where do the shared names appear? | Open next |
|---|---|
| Matching positions | B1 C3 D4 |
| Opposite positions | B1 C4 D3 |

These seven replies distinguish every sheet. Both examples begin **Leo, Mia** and **Mia, Leo**. The matching route would return Kai, Ivy, Ivy on both. The opposite route reaches C4. Try changing the order of just one pair and see which guarantee breaks.

The delivery logs lost the connection between a parcel and the person at a particular locker. What can a success rate lose about the people behind an average?

---

## 1. How can both programs come out ahead?

Program A succeeds 78 times out of 100. B succeeds 62 times. Which one would you trust on **the same cases**?

| Cases | A | B |
|---|---:|---:|
| Easy | 68 of 80 (85%) | 18 of 20 (90%) |
| Hard | 10 of 20 (50%) | 44 of 80 (55%) |

B leads by five percentage points in **each** group. If those rates hold, B leads by five points for every common mix, even though A won on the workloads it actually got. That reversal is called **Simpson’s paradox**.

[Give the programs the same mix](https://thecosmicpattern.github.io/TheCosmicPattern/#simpson). How far apart can the easy shares move before the leader changes?

---

## 2. Can all four signals coexist?

**Should you combine three calibration reports into a single prediction?** Three standardized signals have mutual correlation −0.20. A proposed target T has the same positive correlation with each. If that correlation squared is 0.256, any two signals leave 9/25 of T’s variance unexplained. Together the three would leave −7/25. A squared error cannot be negative. Check whether the reports came from the same conditions before trusting the combined model. The three signals themselves are compatible.

Choose [Exact Prediction](https://thecosmicpattern.github.io/TheCosmicPattern/#trioPaneSchur) to change the square to 0.200. Any two now leave half the variance. All three leave exactly zero. T is a scaled sum of the signals.

In the [card reports](ATLAS.md#which-addresses-can-change-together), every address can change while a sum and a difference stay fixed. Here, exact prediction fixes the target once the signals are known. [Try changing one sign](https://github.com/TheCosmicPattern/relational-distinction/blob/main/RESULTS.md#can-these-signals-share-one-recording) to see how a contradiction can disappear while every correlation magnitude stays fixed.

**Can the residuals reveal how many signals were tested?** With two uncorrelated predictors, propose a correlation of 0.8 between each and T. One leaves $1-0.8^2=9/25$ of the variance. Both would leave $1-2(0.8)^2=-7/25$. The same results now come from smaller sets.

Take any $k+1$ predictors with common correlation $r=(1-k)/(k^2+1)$ and equal positive target correlations with square $v=32/[25(k^2+1)]$. For $m$ of them the proposed linear prediction uses equal weights by permutation symmetry. The predictor matrix is positive definite since $1-r$ and $1+(m-1)r$ are positive. The squared covariance with their sum divided by its variance is $mv/(1+(m-1)r)$. Subtract this from one. At $m=k$ and $m=k+1$ we get the same two residuals for every positive integer $k$. One predictor alone leaves $1-v$, strictly increasing with $k$. [Try changing the count](https://thecosmicpattern.github.io/TheCosmicPattern/#countSlider).

[Keep the magnitudes and reverse a sign on a square](https://thecosmicpattern.github.io/TheCosmicPattern/#trio). Which three-signal checks still agree?

---

## 3. Why `No`, `Zero`, and `Missing` Are Not the Same Thing

A completed survey can record zero complaints. An empty survey file leaves open whether anyone collected responses. If the database writes `0` in both cases, the stored count alone cannot settle which happened.

- Did **0 people** report a problem, or did **nobody collect data**?
- Did someone answer **No (`False`)**, or did they leave the question **blank**?
- In Python, `{False: "flag_off", 0: "count_zero"}` silently erases one of the two entries and leaves you with a 1-item table.

**Try following the labels.** One rule exchanges `False` and the integer `0`. Another leaves both in place. List the destinations from each start. Each start has one missing destination and one extra, four differences in all. Compare the swaps again with both positions labelled zero. The destinations now agree. Remove just one departure and the distinction returns, even though the only label is still zero. [See the proof and exact comparison](https://github.com/TheCosmicPattern/exact-residuals/blob/f45f9a143762d13cc7849c3ef17473fadb14a85d/docs/PROOFS_AND_PLAYBOOKS.md#L83-L93).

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

[Compare the letters by code point](https://thecosmicpattern.github.io/TheCosmicPattern/#twins), then inspect the [source checks in mathlint](https://github.com/TheCosmicPattern/mathlint/blob/main/mathlint.py). Knowing the spelling settles which alphabet was used. Even a complete list of spellings can leave [two occurrences of the same letter indistinguishable](https://github.com/TheCosmicPattern/dossiers/blob/main/CONCEPTS/SCENE_DOSSIER.md#when-can-a-redundant-observation-become-essential).

Move a space between digits. Three hidden digits give 9 when you join the first two and add the third. Join the last two instead and the sum is 7. In base $b$ their difference is $(b-1)$ times the difference of the first two digits. So $b-1$ divides 2. In base two even the largest possible first sum is four. In base three, getting nine forces the first digit to be two, then the difference fixes the middle digit at one. That leaves two for the last digit. [What if every spacing gives the same sum?](https://github.com/TheCosmicPattern/dossiers/blob/main/OPERATORS/OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md#can-irregular-spacing-observations-discern-the-radix-itself)

### Can a remainder hide a whole turn?

[Try four arrivals](https://thecosmicpattern.github.io/TheCosmicPattern/#arrivals) at −½, 2½, 4½ and 9½. Between the first two arrivals a clock with period 1½ makes two turns. A clock with period 3 makes one. Both leave zero remainder.

Now shift each clock as a whole. Which needs the smaller allowance for early or late arrivals? Try consecutive turns first. Then allow three unreported turns. The arrivals stay put and the winner changes. Measure the allowance in **turns** instead. Can you make the clocks tie? [Change the clock of a fluid motion](#can-a-measurement-stay-the-same-while-its-clock-changes). What fixes the rate there?

### When can the calculation itself hide a change?

Read the digits of `−128` exactly and negate the value in signed eight-bit arithmetic with modular wraparound. The result still reads `−128`. The mathematical answer `+128` exceeds the largest signed value, `+127`. Widen before negating to retain the answer, or record signed overflow to detect the exception. [Exact Residuals](https://github.com/TheCosmicPattern/exact-residuals) and [Kernels](https://github.com/TheCosmicPattern/kernels) cover the arithmetic.

---

## Can the missing part of a calculation do useful work?

Five switches control a light. Flipping any one switch changes the light. Knowing its state leaves 16 possible switch settings. Knowing any four switch settings still leaves both light states possible. What is missing depends on the question you want to answer. [Check the switch argument for any number of switches](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#source-arity-and-retained-return).

In a fluid simulation you can ask a question the light alone cannot answer. **How much could the omitted detail change the calculation?** A simulation follows finitely many frequencies. Even when each packet solves its own equation exactly, interactions between packets can produce frequencies outside that selection. Substituting the computed flow into the full equation reveals those missing terms. When their contribution fits the paper’s error bound, the same estimate covers every larger cutoff. The paper gives examples with arbitrarily many separated packets, each with its own nonlinear motion.

### Can a measurement stay the same while its clock changes?

Double a frequency and its viscous decay rate quadruples. Two flows can therefore have exactly the same critical Fourier norm and different decay rates. The paper constructs a regular flow by reversibly exchanging normalized Fourier coefficients of smooth initial data. Undoing the exchange restores the data, but the exchanged frequencies evolved at different rates. Regularity of the constructed flow leaves regularity of the original flow unsettled. For the original flow, a separate estimate bounds the variation of two weighted quantities by tracking the changing enstrophy, a measure of the strength of rotation. [Read the hypotheses and proofs](https://github.com/TheCosmicPattern/navier-stokes/blob/main/docs/analysis/trajectory_return.md#5-multiplicity-of-scenes-return-without-a-small-amplitude-assumption).

You can see the distinction between an endpoint and its history in ordinary division. Dividing 17 successively by 2 and 3, or by 3 and 2, leaves the same final quotient of 2. The first remainders are 1 and 2. The atlas also shows how a changing width affects the apparent displacement along an integer trajectory. [Compare the worked examples](ATLAS.md#when-the-missing-relation-becomes-the-next-calculation).

### Why these five scenes belong to one structure

The parcel logs admit hundreds of sheets. The proposed correlations admit no recording at all. Asking which observations can hold together exposes both possibilities. What ties the evidence together? In [the atlas](ATLAS.md#each-from-all) you can start at any entry and trace every compatible combination. Try the same move on the six receipts. Can you change any delivery while keeping all the replies? Which receipt would reveal the change?

**Now change the rule itself.** Write four zeros. Choose one position to hold the parity of the other three, zero for an even sum and one for an odd sum. Flip the first mark and recompute the chosen position. Where does a second mark flip? When does the first flip disappear? All four rules admit exactly the same completed rows. [What a proof must keep about the rule](RESEARCH.md#when-the-rule-is-also-an-attained-result).

## Where to go next

[Trace a claim to its proof](ATLAS.md#where-can-i-check-a-claim) · [Test an assumption in code](https://github.com/TheCosmicPattern/axioms/blob/main/shipping_pack/F1_16_LIES.md) · [Find an open question](ATLAS.md#where-does-the-argument-still-have-to-cross-scales) · [Explore the workshop](https://thecosmicpattern.github.io/TheCosmicPattern/) · [Find a project](README.md#outstanding-findings)
