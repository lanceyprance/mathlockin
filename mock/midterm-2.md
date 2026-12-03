# Mock Exam 2

**Covers:** exactly the six exam topics on the official exam-information sheet, in the same order. Every part is built on a tutorial or sample-exam question, with new numbers or a twist.

**How to use it:**
- Do it on paper, closed book, **no formula sheet**.
- 2 hours.
- Leave answers in exact form, simplified. Show all your work.
- Mark yourself with the answers at the bottom. Each answer says which topic and § to go back to.

---

## Questions

### Q1. Domain, limits, continuity (Sheet 1 Q1, Q3, Q4, Q7) — 20 marks

a. Find the domain of $f(x,y) = \sqrt{x - y^2} + \ln(4 - x)$ in set notation, and sketch it. (6)

b. Where is $g(x,y) = \frac{\ln(x^2 + y^2 - 1)}{x - y}$ continuous? (4)

c. Show that $\lim_{(x,y)\to(0,0)} \frac{xy^2}{x^2+y^4}$ does not exist. (Hint: straight lines aren't enough.) (5)

d. Find the continuous extension of $h(x,y) = \frac{x^3-y^3}{x-y}$ at the point (2, 2). (5)

---

### Q2. Partial derivatives, chain rule (Sheet 2 Q1, Q3, Q5, Sheet 4 Q1) — 20 marks

a. Find $f_x$, $f_y$, $f_{xx}$, $f_{yy}$, $f_{xy}$ for $f(x,y) = x^3y^2 - e^{2x}\sin y$. (6)

b. Use the chain rule to find w′(0) if w = x²y + yz, with x = eᵗ, y = t² + 1, z = sin t. (6)

c. w is a function of x and y, with x = eʳ cos s, y = eʳ sin s. Express $w_r$ and $w_s$ in terms of $w_x$, $w_y$, r, s, and hence show that $w_r^2 + w_s^2 = e^{2r}(w_x^2 + w_y^2)$. (8)

---

### Q3. Implicit differentiation, Jacobian, linearisation (Sheet 2 Q7, Q11, Sheet 4 Q4) — 20 marks

a. The equation z³ + xz − y² = 1 defines z as a function of x and y. Find $z_x$ and $z_y$ at (1, 1, 1). (7)

b. Let f₁ = x + y + z, f₂ = xy + yz + zx, f₃ = xyz.
   (i) Find the Jacobian matrix. (ii) Evaluate the Jacobian determinant at (1, 2, 3). (7)

c. Find the linearisation of $f(x,y) = \sqrt{x^2+y^2}$ at (3, 4) and use the standard linear approximation to estimate $\sqrt{(3.02)^2 + (3.97)^2}$. (6)

---

### Q4. Directional derivatives, gradients (Sheet 3 Q1–Q4, Exam Q4) — 20 marks

a. f(x, y, z) = xeʸ + yeᶻ. Find ∇f at P = (2, 0, 0) and the rate of change of f at P in the direction of v = ⟨2, 1, 2⟩. (7)

b. For f at P from (a): in which direction does f increase fastest, and what is the maximum rate? (4)

c. g(x, y) = x²y − xy². At (2, 1), find the rate of change in the direction of ⟨3, 4⟩, the direction of fastest decrease and its rate, and the unit directions of zero change. (9)

---

### Q5. Tangent planes, critical points (Sheet 3 Q10, Sheet 4 Q8, Q11, Exam Q5) — 20 marks

a. Find the tangent plane to the level surface xy + yz + zx = 11 at (1, 2, 3). (5)

b. Find and classify all critical points of f(x, y) = x³ + y³ − 3x − 12y + 20. (8)

c. Find and classify the critical points of F(x, y, z) = x³ − 3x + y² + z² + yz using the leading principal minors. (7)

---

### Q6. Lagrange multipliers, second order ODE (Sheet 4 Q19, Sheet 5 Q5, Exam Q6) — 20 marks

a. Find the minimum of x² + y² + z² subject to x + 2y + z = 6 and x − y = 0. Why is there no maximum? (10)

b. Solve the IVP y″ − 2y′ + y = 4eˣ, y(0) = 1, y′(0) = 0. (10)

---

## Answers

<details><summary>Q1 answers</summary>

**a.** √ needs x − y² ≥ 0, i.e. x ≥ y². ln needs x < 4.

$$\text{dom}(f) = \{(x,y) \in \mathbb{R}^2 \mid y^2 \leq x < 4\}$$

Sketch: the parabola x = y² opening to the right (solid, included) and the vertical line x = 4 (dashed, excluded). Shade inside the parabola, left of x = 4. Open circles at the corners (4, ±2).

**b.** ln needs x² + y² − 1 > 0. The fraction needs x ≠ y. g is continuous on its domain:

$$\{(x,y) \in \mathbb{R}^2 \mid x^2 + y^2 > 1 \text{ and } x \neq y\}$$

Everything outside the closed unit disk, with the line y = x removed.

**c.** Along any line y = mx: $\frac{m^2x^3}{x^2 + m^4x^4} = \frac{m^2x}{1+m^4x^2} \to 0$.

Along the parabola x = y²: $\frac{y^4}{y^4+y^4} = \frac12 \to \frac12$.

0 ≠ 1/2, so no limit.

**d.** h(2, 2) = 0/0. x³ − y³ = (x − y)(x² + xy + y²), so the limit is 4 + 4 + 4 = 12.

g(x, y) := h(x, y) when (x, y) ≠ (2, 2), and **g(2, 2) := 12**.

→ Topic 1 §3, §4; Topic 3 §2, §3, §5

</details>

<details><summary>Q2 answers</summary>

**a.** f_x = 3x²y² − 2e^(2x)sin y, f_y = 2x³y − e^(2x)cos y.

$$f_{xx} = 6xy^2 - 4e^{2x}\sin y, \quad f_{yy} = 2x^3 + e^{2x}\sin y, \quad f_{xy} = 6x^2y - 2e^{2x}\cos y$$

**b.** w_x = 2xy, w_y = x² + z, w_z = y. x′ = eᵗ, y′ = 2t, z′ = cos t.

At t = 0: x = 1, y = 1, z = 0. So w_x = 2, w_y = 1, w_z = 1 and x′ = 1, y′ = 0, z′ = 1.

w′(0) = 2(1) + 1(0) + 1(1) = **3**.

**c.** x_r = eʳcos s, y_r = eʳsin s, x_s = −eʳsin s, y_s = eʳcos s.

$$w_r = e^r\cos s\,w_x + e^r\sin s\,w_y, \qquad w_s = -e^r\sin s\,w_x + e^r\cos s\,w_y$$

Square and add. The cross terms ±2e²ʳ sin s cos s w_xw_y cancel:

$$w_r^2 + w_s^2 = e^{2r}(\cos^2 s + \sin^2 s)(w_x^2 + w_y^2) = e^{2r}(w_x^2 + w_y^2)$$

→ Topic 4 §3; Topic 10 §1; Topic 5 §2, §3

</details>

<details><summary>Q3 answers</summary>

**a.** Check: 1 + 1 − 1 = 1 ✓. F = z³ + xz − y².

F_x = z = 1, F_y = −2y = −2, F_z = 3z² + x = 4.

$$z_x = -\frac{F_x}{F_z} = -\frac14, \qquad z_y = -\frac{F_y}{F_z} = \frac12$$

**b.** (i)

$$J = \begin{pmatrix} 1 & 1 & 1 \\ y+z & x+z & x+y \\ yz & xz & xy \end{pmatrix}$$

(ii) At (1, 2, 3): rows (1, 1, 1), (5, 4, 3), (6, 3, 2).

det = 1(8 − 9) − 1(10 − 18) + 1(15 − 24) = −1 + 8 − 9 = **−2**.

**c.** At (3, 4): f = 5, f_x = x/√(x² + y²) = 3/5, f_y = 4/5.

$$L(x,y) = 5 + \frac35(x-3) + \frac45(y-4)$$

L(3.02, 3.97) = 5 + 0.012 − 0.024 = **4.988**.

→ Topic 6 §1; Topic 10 §3; Topic 7 §4

</details>

<details><summary>Q4 answers</summary>

**a.** ∇f = ⟨eʸ, xeʸ + eᶻ, yeᶻ⟩ → **⟨1, 3, 0⟩**. ‖v‖ = 3, u = ⟨2/3, 1/3, 2/3⟩.

D_u f = 2/3 + 1 + 0 = **5/3**.

**b.** Direction of ⟨1, 3, 0⟩ (unit: (1/√10)⟨1, 3, 0⟩). Maximum rate **√10**.

**c.** ∇g = ⟨2xy − y², x² − 2xy⟩ → ⟨3, 0⟩.

- Direction ⟨3, 4⟩: u = ⟨3/5, 4/5⟩, rate 9/5.
- Fastest decrease: −⟨3, 0⟩, unit **⟨−1, 0⟩ = −i**, rate **−3**.
- Zero change: orthogonal to ⟨3, 0⟩: **⟨0, 1⟩ and ⟨0, −1⟩** (±j).

→ Topic 8 §3, §4

</details>

<details><summary>Q5 answers</summary>

**a.** ∇F = ⟨y + z, x + z, x + y⟩ → ⟨5, 4, 3⟩.

5(x − 1) + 4(y − 2) + 3(z − 3) = 0 ⟹ **5x + 4y + 3z = 22**.

**b.** f_x = 3x² − 3 = 0 ⟹ x = ±1. f_y = 3y² − 12 = 0 ⟹ y = ±2. D = f_xx f_yy − f_xy² = 36xy.

| Point | D | f_xx | Verdict | f |
|---|---|---|---|---|
| (1, 2) | 72 | 6 | local min | 2 |
| (−1, −2) | 72 | −6 | local max | 38 |
| (1, −2) | −72 | | saddle | 34 |
| (−1, 2) | −72 | | saddle | 6 |

**c.** ∇F = ⟨3x² − 3, 2y + z, 2z + y⟩ = 0 ⟹ x = ±1, y = z = 0.

$$H = \begin{pmatrix} 6x & 0 & 0 \\ 0 & 2 & 1 \\ 0 & 1 & 2 \end{pmatrix}$$

(1, 0, 0): minors 6, 12, 18 → + + +: **local min**. (−1, 0, 0): minors −6, −12, −18 → no pattern: **saddle**.

→ Topic 9 §4; Topic 11 §4; Topic 13 §3

</details>

<details><summary>Q6 answers</summary>

**a.** g₁ = x + 2y + z, g₂ = x − y.

2x = λ + μ, 2y = 2λ − μ, 2z = λ.

x = y ⟹ λ + μ = 2λ − μ ⟹ λ = 2μ. So z = μ, x = y = 3μ/2.

Constraint: 3μ/2 + 3μ + μ = 11μ/2 = 6 ⟹ μ = 12/11. Point (18/11, 18/11, 12/11).

**Min = 72/11.**

The two planes meet in a line, which goes on forever, so x² + y² + z² has no largest value.

**b.** r² − 2r + 1 = (r − 1)²: double root 1. y_h = (C₁ + C₂x)eˣ.

eˣ **and** xeˣ are both in y_h, so multiply the guess by **x²**: y_p = Ax²eˣ.

Shortcut y = ueˣ: the equation becomes u″ = 4, so u = 2x² and A = 2.

y = (C₁ + C₂x)eˣ + 2x²eˣ.

y(0) = C₁ = 1. y′ = (C₁ + C₂ + C₂x + 4x + 2x²)eˣ, so y′(0) = C₁ + C₂ = 0 ⟹ C₂ = −1.

$$y = (1 - x + 2x^2)e^x$$

→ Topic 14 §3; Topic 16 §2; Topic 17 §3

</details>
