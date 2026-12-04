# MATH20290 exam-morning cheatsheet

Read it top to bottom twice. Cover the right-hand column of each table and say it from memory. That's the drill.

**Sat 5 Dec · 13:00 · Blackrock Exam Centre · 2 h · 6 questions · no formula sheet · exact answers · show all work**

---

## Q1: domain, limits, continuity

**Domain bans**

| Formula has | Need |
|---|---|
| A / B | B ≠ 0 |
| √A | A ≥ 0 |
| 1/√A | A > 0 |
| ln A | A > 0 |
| ln A **downstairs** | A > 0 **and** A ≠ 1 |

**Answer:** dom(f) = {(x, y) ∈ ℝ² | condition **and** condition}

**Sketch:** axes labelled · boundary **solid** if included (≤, ≥) · **dashed** if not (<, >, ≠) · shade the region · mark radius/intercepts · ○ for a missing point.

**Traps:** x = 0 is the **y-axis**. y = 0 is the **x-axis**. xy > 0 means quadrants I and III.

**Limits**

| Situation | Do |
|---|---|
| point is in the domain | f is continuous there → **substitute** (say so) |
| 0/0 | **factor and cancel**, then substitute |
| show "does not exist" | **two paths, two answers** |

**Factoring kit:** x² − y² = (x − y)(x + y) · x³ − y³ = (x − y)(x² + xy + y²) · x − 4y = (√x − 2√y)(√x + 2√y) · group in pairs: xy − y − 2x + 2 = (y − 2)(x − 1)

**Paths to try:** y = 0, x = 0, y = x, y = mx; if those agree, try a **curve**: y = x², x = y², y = x³.

**Continuous where?** Same answer as the domain (polynomials, rationals, e, sin, cos, ln, √ are continuous on their domains).

**Continuous extension at (a, b):** find the limit L, then g(x, y) := f(x, y) for (x, y) ≠ (a, b) and **g(a, b) := L**.

---

## Q2: partial derivatives, chain rule

**f_x:** freeze y. **f_y:** freeze x. f_xy = (f_x)_y = f_yx.

| f | derivative (chain) |
|---|---|
| e^u | e^u · u′ |
| ln u | u′ / u |
| sin u / cos u | cos u · u′ / −sin u · u′ |
| √u = u^(1/2) | u′ / (2√u) |
| uⁿ | n uⁿ⁻¹ u′ |
| tan⁻¹ u | u′ / (1 + u²) |
| u / v | (u′v − uv′) / v² |

**√(sin(x²y³))-type:** three layers: power → trig → inside.

**Chain rule, one parameter:**

w′(t) = w_x·x′(t) + w_y·y′(t) + w_z·z′(t)

→ find x, y, z **at the given t first**, then plug numbers in. (Answers like 0 are common.)

**Chain rule, two parameters:**

w_r = w_x·x_r + w_y·y_r · w_s = w_x·x_s + w_y·y_s

- Given numbers for w_r, w_s → **two simultaneous equations** in w_x, w_y.
- "Hence show w_r² + w_s² = …" → square both lines and add. The cross terms cancel.

---

## Q3: implicit, Jacobian, % change, linearisation

**Implicit** F(x, y, z) = c:

z_x = −F_x / F_z · z_y = −F_y / F_z  (**don't drop the minus**)

Check the point satisfies the equation first. Symmetric in x, y? Swap x ↔ y to get z_y.

**Jacobian:** row i = ∇fᵢ. Columns = x, y, z.

ln(xyz) = ln x + ln y + ln z → row (1/x, 1/y, 1/z). ln(x²yz) → (2/x, 1/y, 1/z).

**3×3 determinant:** a(ei − fh) − b(di − fg) + c(dh − eg). Expand along the row/column with most 0s. Pull a common factor (like e) out of a row.

**% change (power law)** z = k xᵐ yⁿ:

% change in z ≈ m·(% in x) + n·(% in y)

- Bottom → negative power. √ → ½.
- Increase = +, decrease = −, over = +, under = −.
- The constant k (and π, σ, G) **doesn't matter**.

**Linearisation at (a, b):**

L(x, y) = f(a, b) + f_x(a, b)(x − a) + f_y(a, b)(y − b)

→ pick the nice point next to the ugly numbers, then plug the ugly numbers into L.

---

## Q4: gradient, directional derivative

| Asked | Answer |
|---|---|
| gradient | ∇f = ⟨f_x, f_y, f_z⟩ at P |
| unit vector P → Q | v = Q − P, **u = v / ‖v‖** |
| rate of change in direction u | **∇f · u** (u must be unit) |
| direction of fastest increase | ∇f(P) |
| max rate of increase | ‖∇f(P)‖ |
| fastest decrease | −∇f(P), rate −‖∇f(P)‖ |
| zero change (2D), ∇f = ⟨a, b⟩ | ±⟨b, −a⟩ / ‖⟨a, b⟩‖ |
| "can the rate be k?" | only if \|k\| ≤ ‖∇f(P)‖ |
| ∇f from two directional derivatives | ∇f = ⟨r, s⟩, two equations, solve |

‖⟨a, b, c⟩‖ = √(a² + b² + c²). e^(…) factor: work out the exponent at P first (often 0 → e⁰ = 1).

---

## Q5: tangent planes, critical points

**Tangent plane to F(x, y, z) = c at (a, b, c):**

F_x(x − a) + F_y(y − b) + F_z(z − c) = 0 → tidy to Ax + By + Cz = number. Check the point fits.

z = f(x, y) form: z − c = f_x(x − a) + f_y(y − b).

sin/cos level surfaces: evaluate the inside at the point (π, 3π/2, 11π/2…) and use the exact values below.

**Critical points:** solve ∇f = 0. **Factor, don't divide.** Linear equations: substitute one into the next.

**2 variables:** D = f_xx f_yy − f_xy²

| D | f_xx | |
|---|---|---|
| > 0 | > 0 | local **min** |
| > 0 | < 0 | local **max** |
| < 0 | | **saddle** |
| = 0 | | test fails: try paths |

**3 variables:** |H₁| = f_xx, |H₂| = top-left 2×2, |H₃| = det H.

| Signs | |
|---|---|
| + + + | local **min** |
| − + − | local **max** |
| other, all ≠ 0 | **saddle** |
| some 0 | test fails |

Quick saddle: a positive **and** a negative number on the diagonal of H.

Write: "H is positive (negative) definite, so P is a local min (max)."

---

## Q6: Lagrange, second order ODEs

**Lagrange:** ∇f = λ∇g (+ μ∇g₂), plus the constraints.

1. One equation per variable.
2. Simple constraint (z = 1, x = 2)? Substitute it first.
3. **Factor:** x(y − λ) = 0 ⟹ Case I x = 0, Case II y = λ.
4. Each case + constraint → points.
5. Table of f values. Biggest = max, smallest = min.

Circle, ellipse, sphere = compact → max and min exist. Line or plane → only a min (or nothing).

**ODE** ay″ + by′ + cy = f:

**1.** ar² + br + c = 0.

| Roots | y_h |
|---|---|
| r₁ ≠ r₂ real | C₁e^(r₁x) + C₂e^(r₂x) |
| double r | (C₁ + C₂x)e^(rx) |
| k ± iω | e^(kx)(C₁cos ωx + C₂sin ωx) |

k = −b/(2a), ω = √(4ac − b²)/(2a). r = 0 gives a constant C₁.

**2.** Guess y_p:

| Right side | Guess |
|---|---|
| number | A |
| t² (or any poly) | At² + Bt + C (**all** powers) |
| e^(kx) | Ce^(kx) |
| cos βx or sin βx | D cos βx + E sin βx (**both**) |
| sum | add them |

**3. Clash** with y_h? × x. Double root? × x².

**4.** Substitute, match coefficients of t², t, 1, e, cos, sin.

**5.** y = y_h + y_p. **6.** IVP: y(0), y′(0) on the **full** y.

**Clash trick:** y = u·e^(kx) ⟹ u″ + (2k + b)u′ + (k² + bk + c)u = (number). In a clash the last term is 0, so u = Ax drops right out.

**Trig clash** (y″ + β²y = sin βx): y_p = x(A cos βx + B sin βx).

---

## Exact values

| θ | 0 | π/6 | π/4 | π/3 | π/2 | π | 3π/2 | 2π |
|---|---|---|---|---|---|---|---|---|
| sin | 0 | 1/2 | √2/2 | √3/2 | 1 | 0 | −1 | 0 |
| cos | 1 | √3/2 | √2/2 | 1/2 | 0 | −1 | 0 | 1 |

sin(11π/2) = sin(3π/2) = −1 (subtract 2π's). e⁰ = 1 · ln 1 = 0 · ln e = 1 · e^(ln a) = a · e^(2 ln x) = x² · cos² + sin² = 1 · cosh² − sinh² = 1

√8 = 2√2 · √12 = 2√3 · √24 = 2√6 · √27 = 3√3 · √45 = 3√5 · √50 = 5√2 · √80 = 4√5 · 1/√2 = √2/2

---

## In the exam room

- **~20 min per question.** Start with your strongest (Q4 and Q5 are the most mechanical).
- **Easy parts get no partial credit.** Domains, partials, gradients, tangent planes: check signs, check the unit vector, check the point fits.
- **Hard parts get method marks.** If stuck: write the set-up (∇f = λ∇g, the cases, the auxiliary equation, the guess), and keep going.
- **Exact form.** Leave √, π, e, ln; simplify fractions and roots.
- **Show the chain-rule step.** "Use the chain rule rather than substitution."
- **Last 10 minutes:** reread every answer for a dropped minus sign.
