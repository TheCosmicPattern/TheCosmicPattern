# TheCosmicPattern · Atlas of relational distinction

**The same relationships describe what stays fixed and how every address can differ.** Three reports from a deck of 72 cards admit the following assignments when the convention is shared. Each row is a possible reading of the reports. Neither has to come first.

| Convention | A | B | C | A + C | C − B |
|---|---:|---:|---:|---:|---:|
| Remainders after division by 8 | 8 | 66 | 70 | **78** | **4** |
| Remainders after division by 9 | 9 | 65 | 69 | **78** | **4** |

**Try switching the two entries in C.** Every column of addresses still contains the same numbers. The sums become 77 and 79. The differences become 3 and 5. What had kept them fixed was the exclusion of **mixed assignments**. Where does that exclusion come from? [Inspect the reports](#which-addresses-can-change-together).

[**Change who meets**](#who-never-plays-together) · [**Follow the zero**](#can-an-unchanged-address-make-a-difference) · [**Change the relationships**](#what-can-persist-through-a-change-of-participants) · [**Find what survives a fault**](#what-can-be-certified-when-the-source-remains-unknown) · [**Listen for a missing echo**](#where-can-a-zero-hide-motion) · [**Explore the work**](#where-can-i-check-a-claim) · [**Open problems**](#where-does-the-argument-still-have-to-cross-scales)

## Who never plays together?

Six musicians play six trios. Everyone plays three times. Each trio needs exactly one singer. Anyone designated a singer sings at **every** appearance. Can the festival work?

| Programme | Concert 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Original | **ABD** | **BCE** | CDF | DEA | EFB | FAC |
| One exchange | **ABC** | **BDE** | CDF | DEA | EFB | FAC |

<details>
<summary><strong>Find the singers by looking at who is absent</strong></summary>

Six singing appearances require exactly two singers because each appears three times. Their concert lists must be disjoint. Two disjoint lists of length three already cover all six concerts.

In the original programme everyone meets everyone. For instance, A meets B and D, D and E, F and C. Check the other names in the same way. No assignment works.

Exchange C and D in the first two concerts. Now C appears at 1, 3, 6 and E at 2, 4, 5. They never meet. Every other combination still meets. **C and E are the unique solution.** No headcount has changed.

</details>

**Change the cast again.** In the revised programme a substitute can take every one of C’s appearances. Or three different substitutes can each take one. In the latter case, E and all three substitutes can sing. The performance requirement persists, the number of singers changes and the old counting argument no longer applies.

For *any* roster with fixed singing roles, a solution is exactly a selection of musicians whose appearance sets cover all concerts without overlap. Necessity follows from exactly one singer at each concert. For sufficiency, appoint the selected musicians. This correspondence keeps every solution, including different people with identical schedules. If roles can vary freely at each appearance, either six-trio programme admits $3^6=729$ assignments.

[Compare four signals whose smaller collections all work](START_HERE.md#2-can-all-four-signals-coexist) · [Inspect a joint contradiction in Axioms](https://github.com/TheCosmicPattern/axioms/blob/main/shipping_pack/F1_16_LIES.md)

## Which addresses can change together?

In the [presentation deck](https://github.com/TheCosmicPattern/dossiers/blob/main/PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md#which-distinctions-persist-while-the-description-changes), WHO, HOW and WHICH are three named observations. Think of looking up every card that matches all three marks on a slip. Each slip here also carries a remainder. The divisor is missing.

| Slip | Addresses with those marks | Remainder | What the other marks rule out |
|---|---|---:|---|
| A | 8, 9 | 0 | The zero is a real observation. Address 0 is outside this class. |
| B | 65, 66, 68, 71 | 2 | Neither 68 nor 71 has remainder 2 under either convention. |
| C | 64, 67, 69, 70 | 6 | Neither 64 nor 67 has remainder 6 under either convention. |

Try 69. It leaves 5 after division by eight and 6 after division by nine. Under the same convention as 69 on C, only 9 fits A and only 65 fits B. With 70 on C the alternatives reverse. The class membership and the remainder matter together.

**What actually varies?** In the opening table $A+B=74$ and $A+C=78$. Read those equalities in reverse. Among the addresses admitted by the slips, they describe *exactly* the two whole rows. With 78 alone, B can still be 65 or 66 in either row. Including 74 excludes both mixed assignments. The reports leave the convention open. They do not establish that any card moved.

For any two assignments, agreement of both sums is equivalent to

$$
\Delta A+\Delta B=\Delta A+\Delta C=0.
$$

The possible differences therefore have the form $(t,-t,-t)$. Here $t$ can be 0, 1 or −1. The signs describe the same relation from either direction. Nothing in the equations makes A responsible for B or C. In the other direction a weighted total $uA+vB+wC$ agrees throughout exactly when $u=v+w$, since the difference is $(u-v-w)t$ and a nonzero $t$ occurs. Every such total is $v(A+B)+w(A+C)$, including $C-B=4$.

**Which parts have to share a convention?** A and C alone must agree on the divisor to keep 78. B and C alone must agree to keep 4. Requiring both connects all three through C. Independent choices admit eight assignments. Their differences include changing any one address alone, so only the zero linear form stays fixed throughout. Distinguishing the assignments takes one bit in the shared case and three in the independent case, given these slips and the corresponding rule. Each bound counts distinct assignments and is attained by recording the permitted divisor choices.

**A report from elsewhere can settle the choice.** Remainder 8 in B’s class excludes division by eight. It singles out 71 on the new slip and selects the entire second row for the original slips. Remainder 1 in A’s class requires division by eight. With both new slips, the common convention is impossible. Each individual report still has an explanation.

<details>
<summary><strong>Can the relationships change too? Try connecting the slips differently.</strong></summary>

Suppose any link between slips requires the same divisor at its ends. The actual links may be unknown. With A linked to B and B to C, removing the direct A–C link costs nothing. Even if every link can disappear in some permissible arrangement, the sum 78 persists whenever A and C remain connected in each arrangement.

For these three slips with no further information the converse holds. If some allowed arrangement disconnects A from C, choose eight throughout A’s component and nine throughout C’s. The sum is 77. Switching those choices makes 79. Thus a path in every arrangement suffices even when **no single link is indispensable**. A path in the union of all possible arrangements need never occur in any one of them.

The same argument covers any number of slips of these types and any links requiring equality. On each connected component, changing from eight to nine shifts every A by +1 and every B or C by −1. A weighted total persists precisely when the weights on A slips balance those on B and C **in each component of every allowed arrangement**. Each component can switch alone, proving necessity. Adding the zero changes proves sufficiency. A further slip that forces a divisor removes that freedom in its component. Then check the forced values across arrangements too.

</details>

**How many distinct reports can leave the divisor undecided?** Precisely eleven are compatible with either divisor. Eight correspond to addresses 0 through 7 under both, and the other three are above. Thus twelve distinct reports from a common convention identify it, while all eleven together can still leave every address in the opening table unresolved. Repeating a slip arbitrarily often supplies no such guarantee.

[All 133 reports and the three ambiguities](https://github.com/TheCosmicPattern/dossiers/blob/main/PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md#what-changes-when-the-modulus-is-unnamed) · [Reconstruct the choices](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/presentation_deck_hamming_instrument.py) · [Challenge a wrong assignment](https://github.com/TheCosmicPattern/dossiers/blob/main/tests/README.md)

## Can an unchanged address make a difference?

**The address stays zero. Whether the same slip appears twice changes what the other three can be.** Keep A, B and C. Replace the shared divisor rule with the following experiment. D and E are two more reports, for addresses 0 and 1. Each keeps its address under either divisor. Mark a slip 1 for division by nine and 0 for division by eight. The marks are hidden.

| Actual participation | Required number of marks equal to 1 |
|---|---|
| A, D, E | Even |
| B, C, D, E | Even |

These are proposed conditions on the reports. Nothing about the deck alone requires them. **The same D and E participate in both.** In the total count each contributes twice. Consequently A, B and C together have even parity. Conversely every such choice works. Choose D freely, then E to satisfy the first condition. The second holds automatically. Each visible assignment has two distinct explanations.

| Possible addresses A, B, C | Sum |
|---|---:|
| 8, 66, 70 | 144 |
| 8, 65, 69 | 142 |
| 9, 66, 69 | 144 |
| 9, 65, 70 | 144 |

The sum stays **even**. Why? Each of A, B and C has an even address for mark 0 and an odd address for mark 1. Require an odd count in the second condition instead. Now the other four assignments occur and every sum is odd. **Look at any two addresses alone. Their joint counts agree exactly in the two experiments.** Any two choices allow exactly one completion for either required parity.

**Even all the differences can agree.** Take every ordered difference of whole triples, including repetitions. The even and odd experiments have the same differences with the same counts. Exchanging the available addresses on A, B and C sends a triple $x$ to $(17,131,139)-x$. This exchanges even with odd, with two explanations per triple in either case. It reverses every difference. Both directions already occur equally often.

What the list omits is **which differences occur together at the same triple**. Look for $(0,-1,-1)$ and $(1,0,-1)$ measured from any one triple. The first requires B to be 66 and C to be 70. The second also requires A to be 8. Both occur at (8,66,70) in the even experiment. Each occurs separately in the odd experiment, where no triple admits both. No starting triple was chosen in advance. Their common incidence identifies it.

**Change who participates.** Replace D in the second condition by a separate slip with the very same readings as D, free to use its own divisor. All eight assignments now fit. For any A, B and C choose E freely. The two conditions fix the two D marks separately. Address 0 still appears wherever expected.

**Change the relationships again.** Use A, B and E in one even condition and C and E in the other. D can leave altogether. E occurs twice, so the same four even assignments survive. Now each has only one explanation on the participating slips. The visible alternatives survive a change in the number of ways they can occur.

<details>
<summary><strong>Which changes of participants preserve this conclusion at any finite size?</strong></summary>

Use any consistent finite system of parity conditions on freely variable binary marks. A specified collection has fixed parity exactly when it is the set of participants appearing an odd number of times in some selection of conditions. Add the required parities of those conditions to get its value. Thus completely different participants and conditions may support the same distinction.

For the converse, represent each condition by its incidence row over the field of two elements. If the requested row lies outside their span, extend a basis of the span by that row, then complete the basis. A linear functional zero on the span and one on the requested row exists by assigning values on this basis. Its values on the coordinate vectors specify a change of marks. This change preserves every condition and reverses the requested parity. Applying it to any solution exhibits the missing alternative.

Across different admissible systems the answer persists exactly when every system with a solution enforces the same value and at least one has a solution. The selection of conditions proving it may change each time. With additional restrictions on the marks the span argument still certifies a fixed parity, but its converse needs a fresh check.

[Compare invisible changes in every proper subdivision](https://github.com/TheCosmicPattern/exact-residuals/blob/main/docs/PROOFS_AND_PLAYBOOKS.md#what-survives-every-proper-subdivision)

</details>

<details>
<summary><strong>Run the comparison on the published deck</strong></summary>

From the root of [Dossiers](https://github.com/TheCosmicPattern/dossiers/tree/3496de52b44d4faaf30e81d8d7b21e8ae2241a59), run this with Python 3. It reconstructs the alternatives from the named observations, then compares every deletion and a repeated zero with independent participation.

```python
from collections import Counter
from itertools import product
from demonstrators.presentation_deck_hamming_instrument import (
    deck_observations, possible_sources,
)

deck = deck_observations(expanded=True)
fields = ("WHO", "HOW", "WHICH")
sources = ("mod8", "mod9")
index = possible_sources(deck, fields, sources)

def choices(i, remainder):
    report = tuple(deck[k][i] for k in fields) + (remainder,)
    return [(bit, address) for bit, key in enumerate(sources)
            for address in index[report][key]]

A, B, C, D, E = [choices(*r) for r in [(8, 0), (66, 2), (70, 6), (0, 0), (1, 1)]]

all_rows = {(a, b, c) for (_, a), (_, b), (_, c) in product(A, B, C)}
shared = {(a, b, c) for (i, a), (j, b), (k, c) in product(A, B, C) if i == j == k}
outer = {(a, b, c) for a, b, c in all_rows if a + c == 78}
assert len(all_rows) == 8 and len(outer) == 4
assert shared == {(8, 66, 70), (9, 65, 69)}
assert shared == {(a, b, c) for a, b, c in outer if a + b == 74}

def assignments(parity, separate=False):
    for a, b, c, d, e in product(A, B, C, D, E):
        if (a[0] + d[0] + e[0]) % 2:
            continue
        for other in (D if separate else [d]):
            if (b[0] + c[0] + other[0] + e[0]) % 2 == parity:
                yield a[1], b[1], c[1]

even, odd = [list(assignments(p)) for p in (0, 1)]
def differences(rows, x):
    return [tuple(b-a for a, b in zip(x, y)) for y in rows]

def counts(rows):
    return Counter(d for x in rows for d in differences(rows, x))

def common(rows):
    required = {(0, -1, -1), (1, 0, -1)}
    return {x for x in rows if required.issubset(differences(rows, x))}

assert counts(even) == counts(odd)
assert common(even) == {(8, 66, 70)} and not common(odd)
assert Counter(map(sum, even)) == {142: 2, 144: 6}
assert {sum(row) % 2 for row in odd} == {1}
for i in range(3):
    def omit(rows):
        return Counter(row[:i] + row[i+1:] for row in rows)
    assert omit(even) == omit(odd)
assert set(assignments(0, True)) == set(even + odd)
assert len(set(even + odd)) == 8
changed = [(a[1], b[1], c[1]) for a, b, c, e in product(A, B, C, E)
           if (a[0] + b[0] + e[0]) % 2 == (c[0] + e[0]) % 2 == 0]
assert Counter(even) == Counter(changed + changed)
print("Even sums", Counter(even), "Odd sums", Counter(odd))
```

</details>

## What can persist through a change of participants?

A consistent answer within each setting can still change across settings. Even the meaning of a repeated mark may change. Specify what makes reports comparable and what would count as the same distinction. For the concerts we can compare **feasibility** across different rosters. Comparing **who sings** also requires evidence of identity.

For a report $r$, let $W_s(r)$ contain every compatible arrangement in situation $s$. A situation can have its own participants, relationships and ways of reporting. Write $q_s(w)$ for the aspect of an arrangement we want to compare, expressed on a common scale or in a common language.

$$
Q(r)=\bigcup_s \{q_s(w)\mid w\in W_s(r)\}.
$$

| What survives across the allowed situations? | How to tell |
|---|---|
| A definite answer | Exactly one value occurs in $Q(r)$. Keep at least one witness and rule out every different answer. Different situations may supply different reasons. |
| A definite exclusion | The excluded value occurs in none of the compatible arrangements. To infer anything about an actual event also establish that some arrangement is possible. |
| An unresolved distinction | Exhibit compatible arrangements with different answers. They may belong to different situations, even when every individual situation has a unique answer. |
| An inconsistency | No arrangement fits. A missing report ordinarily leaves choices open. An observed zero can instead rule choices out. |

**Why this works.** Each possible arrangement contributes its answer. A single answer is possible exactly when there is a witness and no competing answer anywhere in the union. For several simultaneous reports, the arrangement must satisfy them *together* before taking the union. Otherwise the mixed rows reappear. No universal list of participants, sequence of observations or preferred direction is required.

<details>
<summary><strong>How much of a relation can survive with no agreement about individual names?</strong></summary>

For the concert question, replace each musician by their complete set of appearances. Keep repeated sets with their multiplicities. The possible covers, with the number of ways to realize each, survive arbitrary renaming. For a nonempty appearance set used in a cover, choose one of its musicians. Multiply these counts across the cover. If there are musicians who never appear, each can independently be designated or left out. Forgetting multiplicity would lose those choices.

The converse fails. An affirmative answer alone cannot recover that collection of sets. Splitting C among three substitutes preserved feasibility while changing the collection itself. A description can be exact for one distinction and incomplete for another.

</details>

[How losses can coexist](https://github.com/TheCosmicPattern/exact-residuals/blob/main/docs/PROOFS_AND_PLAYBOOKS.md#which-losses-can-leave-the-same-occurrences-together) · [The formal statement `shared_loss_iff`](https://github.com/TheCosmicPattern/exact-residuals/blob/main/lean/PRCTOne/UnboundedTessellation.lean) · [Which alignments survive subdivision?](https://github.com/TheCosmicPattern/exact-residuals/blob/main/docs/PROOFS_AND_PLAYBOOKS.md#which-alignments-survive-a-change-of-subdivision)

## What can be certified when the source remains unknown?

**The rise is 4. Neither height is certain.** In a network of four stations with height zero at station 0, at most one link reports a wrong rise. Can you tell which one?

| Reading along the arrow | 0 → 1 | 1 → 3 | 0 → 2 | 2 → 3 | 1 → 2 |
|---|---:|---:|---:|---:|---:|
| Reported | 8 | 7 | 7 | 3 | 4 |
| Heights (0, 3, 7, 10) | **3** | 7 | 7 | 3 | 4 |
| Heights (0, 8, 12, 15) | 8 | 7 | **12** | 3 | 4 |

The routes from 1 to 2 through 0, through 3 and directly report −1, 4 and 4. They share no link. A single wrong reading can spoil only one route, so the fault is on the route through 0. Either link there could account for it. The table shows both possibilities. A clearance rule requiring a rise above 3 is already satisfied. A rule requiring station 2 to stand above 10 still needs evidence.

[Move the fault back to the far side](https://github.com/TheCosmicPattern/notes/blob/main/notes/E3_SLAM_HOLONOMY_BRIEF.md#what-remains-certain-when-both-heights-change) and the individual heights become certain. The rise is guaranteed for **every** report fitting the fault model. The individual heights depend on which report arrived.

### How far does that distinction extend?

Take every possible underlying arrangement. Join two whenever they could produce a common report, even when different participants or different faults are involved. These links express ambiguity. They have no time order.

**The connected components describe exactly what is recoverable in every case.** Anything always recoverable must agree across each link, hence along every chain. Conversely, every explanation of a given possible report belongs to one component because they all share that report. Any quantity constant on each component can therefore be recovered. An impossible report has no such witness. A particular report may settle much more.

This is the [observability question in Theorem 2C(4)](https://github.com/TheCosmicPattern/relational-distinction/blob/main/RH_UNIFIED_MANUSCRIPT.md#L329) with alternatives for the observation itself. Compare the [changing links among slips](#which-addresses-can-change-together). There, links require a **shared choice in one arrangement**. Here, neighbouring explanations can share *different reports at different links*. Requiring one report along an entire chain would miss necessary agreements.

<details>
<summary><strong>How do missing and wrong measurements differ?</strong></summary>

Remove the known missing positions. Suppose at most $t$ remaining coordinates can be replaced arbitrarily. Two clean records can share a report exactly when they differ in at most $2t$ positions. Each explanation accounts for at most $t$ differences. Conversely split the disagreements into two parts of at most $t$ each and take the values of opposite records on those parts.

A quantity is uniformly recoverable exactly when records with different values of that quantity differ in more than $2t$ surviving places. For the rise between stations this distance is the smallest number of links whose removal separates them. [Proof for rotations, correlated failures and arbitrary groups](https://github.com/TheCosmicPattern/dossiers/blob/main/shipping_pack/E3_SLAM_HOLONOMY_BRIEF.md#what-remains-certain-when-both-heights-change).

</details>

<details>
<summary><strong>How can losing one bit leave a whole smaller code intact?</strong></summary>

In the seven-position code, the labels of positions containing a 1 have bitwise XOR zero. Mark position 1 missing and allow one further bit error. Group the six visible labels by what remains of them when changes by label 1 are ignored. The groups are {2,3}, {4,5} and {6,7}. Each reports the parity of its ones.

| Received positions 1 through 7 | Parities | Corrected parities |
|---|---|---|
| missing, 1, 0, 0, 0, 1, 0 | 1, 0, 1 | **1, 1, 1** |

In the clean word these parities must all agree. The two high bits of the label XOR require the first and last parities to agree and the middle and last to agree. One visible error changes just one parity. The corrected result also certifies an odd number of visible ones. No individual position has a uniform guarantee. Flipping the missing bit and both bits of one group preserves the code and changes just two visible places.

**Any pattern of missing labels.** In a binary Hamming code of length $2^r-1$, let $S$ contain zero and all XORs of erased labels. Treat labels differing by an element of $S$ as equivalent. Ignore the class $S$ itself and take the parity in every other class. The clean parity vector satisfies the same check on the nonzero labels of the quotient space. Every vector passing that check is possible. Place one bit per class to realize its parity and cancel the remaining XOR in $S$ with erased labels. With a single visible error the class of the observed XOR identifies the parity to reverse, unless that XOR belongs to $S$, in which case no correction is needed.

**Why nothing uniformly recoverable is missing.** For two words with identical class parities, change the differing visible bits two at a time within each nonzero class, and individually inside $S$. At each change, the label XOR lies in $S$, so erased bits can compensate. Each step joins clean words at visible distance at most two. Any remaining difference confined to erased bits takes one last step. The words therefore lie in one ambiguity component. Together with recovery, this proves that these parities distinguish exactly the components, even when no nonzero class remains.

**Try three erasures in the fifteen-position code.** Erase 1 and 2. Since their XOR is 3, erasing 3 as well leaves the same three class parities, on 4–7, 8–11 and 12–15. They agree and carry one bit together. Erase 4 instead of 3 and only one nonzero class remains, 8–15. Its parity is forced to zero. The number of missing readings is identical. Their relationships decide whether anything variable is still certain.

[Decoder](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/presentation_deck_hamming_instrument.py) · [Exhaust all 128 erasure patterns](https://github.com/TheCosmicPattern/dossiers/blob/main/tests/README.md#what-remains-certain-when-the-source-is-ambiguous) · [Compare position labels across Rubicon](https://github.com/TheCosmicPattern/Rubicon/blob/main/verify_rubicon.py)

</details>

### Where did the missing contribution go?

**No fresh contribution at 8. A nonzero contribution at 8 in the result.** Write $r_a(n)$ for the remainder of $n$ modulo $a$. Reading $r_4$ at the integer part of $n/2$ retains a contribution at 8 because

$$
r_4(\lfloor n/2\rfloor)=(r_8(n)-r_2(n))/2.
$$

At 6 and 7 the value is 3. At 8 it falls to zero. Ignoring the 8 column on the grounds that nothing new was added there would erase the entire rise at 6. A second doubling with no fresh additions leaves $(r_{16}-r_4)/4$. Which columns are available for a change and which are present in the result are different questions.

<details>
<summary><strong>What survives if the scale itself changes at every step?</strong></summary>

Use the squared norm with weight $1/[n(n+1)]$ on positive integers. Write $C_q f(n)=f(\lfloor n/q\rfloor)$ with the value at 0 set to zero. A whole block from $qk$ through $q(k+1)-1$ has weight $1/[qk(k+1)]$ by telescoping. Thus $\|C_q f\|=\|f\|/\sqrt q$. Sampling only the multiples would lose that identity.

For any integer scales $q_j\ge2$, suppose $v_j=C_{q_j}v_{j-1}+W_j$. The constant 1 has a specific missing part under this change of scale, the indicator $e_q$ of $1\le n<q$. Consequently

$$
1-v_j=C_{q_j}(1-v_{j-1})+(e_{q_j}-W_j).
$$

**The results approach 1 exactly when the additions approach their changing missing parts in norm.** In one direction subtract the carried error. In the other, each step leaves at most $1/\sqrt2$ of the preceding error in norm, so the initial error and any fixed finite prefix vanish in the limit. If all subsequent addition errors are at most $\epsilon$, their combined norm is at most $\epsilon/(1-1/\sqrt2)$.

**What if the scale can stay unchanged?** During $2h$ unchanged steps, add $r_2/h$ a total of $h$ times and subtract it just as often. The net change is zero. Alternating signs keeps the excursion to $r_2/h$ in magnitude. With all positive signs together at the start it reaches $r_2$, however large $h$ becomes. Even knowing every step size and the exact return misses this difference.

A block starts with a dilation and includes the unchanged steps until the next dilation. Within it, keep a running sum of the differences $e_{q_j}-W_j$, starting afresh at each dilation. If dilations continue indefinitely, the results approach 1 **exactly when the largest norm of a running sum in each block tends to zero**. [D3-T(4) derives this for changing targets as well](https://github.com/TheCosmicPattern/relational-distinction/blob/main/RH_UNIFIED_MANUSCRIPT.md#L904). Whether restricted columns can realize the necessary additions remains a separate question.

</details>

Two other uses of the distinction are easy to try. In [the remainder table](https://github.com/TheCosmicPattern/relational-distinction/blob/main/RESULTS.md#which-rows-keep-the-whole-norm-in-view), exchanging row 8 for row 10 preserves the row count and makes a bound possible. In [a model’s output scores](https://github.com/TheCosmicPattern/kernels/blob/main/docs/argmax_prescreen.md#what-it-does), discarding a term of size $2^{-80}$ makes the winning row look tied even to a scan of every row.

## Where can a zero hide motion?

[Send a pulse down a string.](https://thecosmicpattern.github.io/TheCosmicPattern/#string) A quiet end can mean rest, a wave still travelling away, or absorption at the far support. With a matched damper the support moves while the echo vanishes. With a heating damper the motion changes the conditions for its own return.

The shared observation can hide change *throughout* an interval. Let three strings meet at a moving support. Their impedances are 1, 2 and 3. Incoming amplitudes of 2, −1 and 1 contribute **2, −2 and 3** to the force balance. The first two contributions cancel. Reverse both and the weighted total stays 3. Reverse the first alone and the total becomes −1. At the same positive damping the heating rate falls to one ninth.

Why? Write $x$ for the total from the contributions being reversed and $y$ for all the rest. At the same damping the change in heating rate is proportional to

$$
(y-x)^2-(y+x)^2=-4xy.
$$

At positive damping, equal heating rates at the same heat mean $xy=0$. **Which sum vanishes can itself change during the motion.** For equal heat histories the condition holds throughout, with both sums evaluated at that shared history. Equal heat at the end allows much more. [Two pulses finish at the same heat and velocity but leave the support in different places.](START_HERE.md#can-a-later-return-reveal-the-direction)

[Unknown initial motion](https://github.com/TheCosmicPattern/dossiers/blob/main/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-if-the-string-is-already-moving) · [The support that never moves](https://github.com/TheCosmicPattern/dossiers/blob/main/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-is-measurable-at-the-support-that-never-moves) · [All derivatives vanish at the contact](START_HERE.md#can-every-derivative-vanish-and-the-support-still-move)

## Where can I check a claim?

Follow the question across the workshop. Each link opens the example, its evidence or the condition limiting the comparison.

| Question | A place to try it | A change worth following |
|---|---|---|
| What counts as the same observation? | [Dossiers · final sigma](https://github.com/TheCosmicPattern/dossiers/blob/main/CONCEPTS/SCENE_DOSSIER.md#when-can-a-redundant-observation-become-essential) | A separately available check changes which observations are essential. [mathlint](https://github.com/TheCosmicPattern/mathlint/blob/main/mathlint.py) distinguishes source spelling from the identifier in a program. |
| When can we carry a claim across descriptions? | [Relational Distinction · results and scope](https://github.com/TheCosmicPattern/relational-distinction/blob/main/RESULTS.md) | Try the [Rubicon permutation](https://github.com/TheCosmicPattern/Rubicon/blob/main/verify_rubicon.py). Agreement on 16 of 128 words extends to all 128 under an explicit change of bit positions. |
| What happens when the mix changes? | [Two programmes trade places in the total](START_HERE.md#1-how-can-both-programs-come-out-ahead) | [Exact Residuals · historical table](https://github.com/TheCosmicPattern/exact-residuals/blob/main/benchmarks/real_world_audit.py) keeps the counts behind a change of weights. Compare [joint feasibility](#who-never-plays-together) when even the counts stay fixed. |
| [Where did the missing contribution go?](#where-did-the-missing-contribution-go) | [Kernels · arithmetic and storage](https://github.com/TheCosmicPattern/kernels/blob/main/docs/README.md) | [Prismatic Lens · proof](https://github.com/TheCosmicPattern/prismatic-lens/blob/main/proof/PROOF.md) separates the digit calculation from carrying. [Collatz · start at 7](https://github.com/TheCosmicPattern/collatz/blob/main/examples/worked_run_7.py) keeps a concrete descent distinct from [universal termination](https://github.com/TheCosmicPattern/collatz/blob/main/OPEN_STATEMENTS.md). |
| How can every local answer fit while the whole fails? | [Axioms · worked failures](https://github.com/TheCosmicPattern/axioms/blob/main/shipping_pack/F1_16_LIES.md) | [Notes · derivations](https://github.com/TheCosmicPattern/notes/tree/main/tex) and [executable checks](https://github.com/TheCosmicPattern/notes/tree/main/verify) let you compare the conditions for correction on graphs with the [shared losses](https://github.com/TheCosmicPattern/exact-residuals/blob/main/docs/PROOFS_AND_PLAYBOOKS.md#which-losses-can-leave-the-same-occurrences-together). |

The [technical atlas of notation and interrogatives](https://github.com/TheCosmicPattern/dossiers/blob/main/PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md) connects 21 files. For a concrete distinction, compare [a mark above or below a line](https://github.com/TheCosmicPattern/dossiers/blob/main/VINCULUM/VINCULUM_DOSSIER.md) with [a choice of how to name an occurrence](https://github.com/TheCosmicPattern/dossiers/blob/main/NOMINAL/NOMINAL_DOSSIER.md). The deck’s NOT is a particular column. Mathematical exclusion, an operation that cannot proceed and a record that was never collected have different consequences. [Try zero, false and missing.](START_HERE.md#3-why-no-zero-and-missing-are-not-the-same-thing)

## Where does the argument still have to cross scales?

These investigations are open. Each example illustrates a specific obstacle. Follow its question to the statement that would have to hold beyond the example.

| Investigation | Concrete entry | Outstanding question |
|---|---|---|
| Birch and Swinnerton-Dyer | [Two integer matrices with determinant four](https://github.com/TheCosmicPattern/bsd/blob/main/examples/worked_run.py) | [What integral information must agree across all places, including at higher rank?](https://github.com/TheCosmicPattern/bsd/blob/main/OPEN_STATEMENTS.md) |
| Hodge | [Recovering cycles from intersection data](https://github.com/TheCosmicPattern/hodge/blob/main/examples/worked_run.py) | [Where would uniform bounds on degrees and denominators come from across a family?](https://github.com/TheCosmicPattern/hodge/blob/main/OPEN_STATEMENTS.md) |
| Navier–Stokes | [Changing the helicity signs of a 3, 4, 5 triad](https://github.com/TheCosmicPattern/navier-stokes/blob/main/examples/worked_run.py) | [What controls the accumulated contribution along the actual flow as the frequency cutoff increases?](https://github.com/TheCosmicPattern/navier-stokes/blob/main/OPEN_STATEMENTS.md) |
| P versus NP | [Shared assignments at a Boolean gate](https://github.com/TheCosmicPattern/p-vs-np/blob/main/examples/worked_run.py) | [What is the total bit cost of preserving consistency as the input grows?](https://github.com/TheCosmicPattern/p-vs-np/blob/main/OPEN_STATEMENTS.md) |
| Yang–Mills | [Commuting and noncommuting directions](https://github.com/TheCosmicPattern/yang-mills/blob/main/examples/worked_run.py) | [What gap persists in physical units as spacing shrinks and volume grows?](https://github.com/TheCosmicPattern/yang-mills/blob/main/OPEN_STATEMENTS.md) |

For the Riemann investigation, compare the [workshop’s result ledger](https://github.com/TheCosmicPattern/relational-distinction/blob/main/RESULTS.md) with the [fork of an external formalization](https://github.com/TheCosmicPattern/riemann-masullo). The fork has its own authorship and proof obligations.

[Workshop and measurements](README.md) · [Worked guide](START_HERE.md) · [Interactive experiments](https://thecosmicpattern.github.io/TheCosmicPattern/) · [Return to the opening comparison](#which-addresses-can-change-together)
