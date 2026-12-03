# Mock Exam 3

**Covers:** the six exam topics on the official exam-information sheet, in the same order (Q1–Q6). New numbers and new functions throughout.

**How to use it:**
- Paper, closed book, **no formula sheet**, non-programmable calculator.
- 2 hours.
- Exact answers, simplified. Show all your work.
- Mark yourself with the answers at the bottom.

---

## Questions

### Q1. Domain, limits, continuity — 20 marks

Consider

$$f(x,y) = \frac{\ln(xy)}{\sqrt{9 - x^2 - y^2}}$$

a. Determine the domain of f in set notation. (6)

b. Sketch the domain. (4)

c. Find $\lim_{(x,y)\to(1,-1)} \frac{x^2-y^2}{x+y}$. (5)

d. Show that $\lim_{(x,y)\to(0,0)} \frac{xy}{x^2+2y^2}$ does not exist. (5)

---

### Q2. Partial derivatives, chain rule — 20 marks

a. Find $f_x$ and $f_y$ for $f(x,y) = x^2e^{-y/x}$. (6)

b. Use the chain rule to find w′(π/4) if w = xy + z², with x = cos t, y = sin t, z = t. (7)

c. w is a function of x and y, with x = u + v and y = u − v. Express $w_u$ and $w_v$ in terms of $w_x$ and $w_y$, and hence show that $w_uw_v = w_x^2 - w_y^2$. (7)

---

### Q3. Implicit differentiation, Jacobian, percentage change — 20 marks

a. The equation x² + y² + z² + xyz = 4 defines z implicitly as a function of x and y. Find $z_x$ and $z_y$ at (1, 1, 1). (7)

b. Let f₁ = xy, f₂ = yz, f₃ = zx.
   (i) Find the Jacobian matrix. (ii) Find the Jacobian determinant as a function of x, y, z, and evaluate it at (1, 2, 3). (7)

c. The resistance of a wire is $R = \frac{4\rho L}{\pi d^2}$, where ρ is constant, L is the length and d the diameter. Find the approximate percentage change in R if L increases by 1% and d decreases by 2%. (6)

---

### Q4. Directional derivatives, gradients — 20 marks

Let f(x, y, z) = xyz + x², P = (1, 2, −1) and Q = (3, 4, 0).

a. Find ∇f at P. (4)

b. Find a unit vector u pointing from P towards Q. (3)

c. Find the rate of change of f at P in the direction of u. What does your answer tell you? (5)

d. In which direction does f increase fastest at P? What is the maximum rate? (4)

e. Is there a direction in which the rate of change of f at P equals 3? Explain. (4)

---

### Q5. Tangent plane, critical points — 20 marks

a. Find the tangent plane to the level surface x² + y² − z = 1 at (1, 2, 4). (5)

b. Find and classify all critical points of f(x, y) = x⁴ + y⁴ − 4xy + 1. (8)

c. Show that g(x, y, z) = x² + y² + z² − xy + yz − 3x has exactly one critical point, find it, and classify it using the leading principal minors. (7)

---

### Q6. Lagrange multipliers, second order IVP — 20 marks

a. Find the maximum and minimum values of f(x, y, z) = x + y + z subject to x² + 2y² + 4z² = 7. (10)

b. Solve the IVP y″ + 2y′ + 5y = 5x + 2, y(0) = 1, y′(0) = 0. (10)

---

## Answers

<details><summary>Q1 answers</summary>

**a.** ln needs xy > 0. The root is downstairs, so 9 − x² − y² > 0.

$$\text{dom}(f) = \{(x,y) \in \mathbb{R}^2 \mid xy > 0 \text{ and } x^2 + y^2 < 9\}$$

xy > 0 means x and y have the same sign: the open first and third quadrants.

**b.** The open disk of radius 3, keeping only the first and third quadrants. Circle dashed. Both axes dashed (xy = 0 is excluded). Shade the two quarter-disks.

**c.** 0/0. (x − y)(x + y)/(x + y) = x − y → 1 − (−1) = **2**.

**d.** x-axis (y = 0): 0/x² = 0 → 0. Line y = x: x²/(3x²) = 1/3 → 1/3. Different, so no limit.

→ Topic 1 §3, §4; Topic 3 §2, §4

</details>

<details><summary>Q2 answers</summary>

**a.** Product rule for f_x. The chain rule on e^(−y/x) gives the factor ∂/∂x(−y/x) = y/x².

$$f_x = 2xe^{-y/x} + x^2\cdot\frac{y}{x^2}e^{-y/x} = (2x + y)e^{-y/x}$$

$$f_y = x^2\cdot\left(-\frac1x\right)e^{-y/x} = -xe^{-y/x}$$

**b.** w_x = y, w_y = x, w_z = 2z. x′ = −sin t, y′ = cos t, z′ = 1.

w′(t) = −sin²t + cos²t + 2t = cos 2t + 2t.

w′(π/4) = cos(π/2) + π/2 = **π/2**.

**c.** x_u = 1, y_u = 1, x_v = 1, y_v = −1.

$$w_u = w_x + w_y, \qquad w_v = w_x - w_y$$

$$w_uw_v = (w_x + w_y)(w_x - w_y) = w_x^2 - w_y^2$$

→ Topic 4 §3; Topic 5 §2, §3

</details>

<details><summary>Q3 answers</summary>

**a.** Check: 1 + 1 + 1 + 1 = 4 ✓. F = x² + y² + z² + xyz.

F_x = 2x + yz = 3, F_y = 2y + xz = 3, F_z = 2z + xy = 3.

$$z_x = -\frac33 = -1, \qquad z_y = -1$$

**b.** (i)

$$J = \begin{pmatrix} y & x & 0 \\ 0 & z & y \\ z & 0 & x \end{pmatrix}$$

(ii) Expand along row 1: y(zx − 0) − x(0 − yz) + 0 = **2xyz**. At (1, 2, 3): **12**.

**c.** R = (4ρ/π)·L¹·d⁻². % change ≈ 1(1) − 2(−2) = **5% increase**.

→ Topic 6 §1; Topic 10 §3; Topic 7 §3

</details>

<details><summary>Q4 answers</summary>

**a.** ∇f = ⟨yz + 2x, xz, xy⟩ → ⟨−2 + 2, −1, 2⟩ = **⟨0, −1, 2⟩**.

**b.** v = Q − P = ⟨2, 2, 1⟩, ‖v‖ = 3, **u = ⟨2/3, 2/3, 1/3⟩**.

**c.** ∇f · u = 0 − 2/3 + 2/3 = **0**. f doesn't change (to first order) moving towards Q: u is orthogonal to ∇f.

**d.** Direction of ⟨0, −1, 2⟩, unit (1/√5)⟨0, −1, 2⟩. Maximum rate **√5**.

**e.** No. Every rate lies between −√5 and √5, and √5 ≈ 2.24 < 3.

→ Topic 8 §3, §4

</details>

<details><summary>Q5 answers</summary>

**a.** F = x² + y² − z. ∇F = ⟨2x, 2y, −1⟩ → ⟨2, 4, −1⟩.

2(x − 1) + 4(y − 2) − (z − 4) = 0 ⟹ **2x + 4y − z = 6**.

**b.** f_x = 4x³ − 4y = 0 ⟹ y = x³. f_y = 4y³ − 4x = 0 ⟹ x = y³ = x⁹.

x⁹ − x = x(x⁸ − 1) = 0 ⟹ x = 0, ±1. Points (0, 0), (1, 1), (−1, −1).

f_xx = 12x², f_yy = 12y², f_xy = −4. D = 144x²y² − 16.

- (0, 0): D = −16 < 0: **saddle**.
- (±1, ±1): D = 128 > 0, f_xx = 12 > 0: **local min**, value 1 + 1 − 4 + 1 = −1.

**c.** ∇g = ⟨2x − y − 3, 2y − x + z, 2z + y⟩ = 0.

Third: z = −y/2. Second: 2y − x − y/2 = 0 ⟹ x = 3y/2. First: 3y − y − 3 = 0 ⟹ y = 3/2.

One solution: **(9/4, 3/2, −3/4)**.

$$H = \begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & 1 \\ 0 & 1 & 2 \end{pmatrix}, \quad |H_1| = 2,\ |H_2| = 3,\ |H_3| = 2(3) + 1(-2) = 4$$

+ + +: **local minimum** (value −27/8).

→ Topic 9 §4; Topic 11 §4; Topic 13 §3

</details>

<details><summary>Q6 answers</summary>

**a.** ∇f = ⟨1, 1, 1⟩, ∇g = ⟨2x, 4y, 8z⟩.

1 = 2λx, 1 = 4λy, 1 = 8λz ⟹ x = 1/(2λ), y = 1/(4λ), z = 1/(8λ).

Constraint: (1/λ²)(1/4 + 2/16 + 4/64) = 7/(16λ²) = 7 ⟹ λ = ±1/4.

- λ = 1/4: (2, 1, 1/2), f = 7/2.
- λ = −1/4: (−2, −1, −1/2), f = −7/2.

The ellipsoid is compact. **Max 7/2, min −7/2.**

**b.** r² + 2r + 5 = 0 ⟹ r = −1 ± 2i. y_h = e^(−x)(C₁cos 2x + C₂sin 2x).

Guess y_p = Ax + B: 2A + 5Ax + 5B = 5x + 2 ⟹ A = 1, B = 0. y_p = x.

y(0) = C₁ = 1. y′(0) = −C₁ + 2C₂ + 1 = 0 ⟹ C₂ = 0.

$$y = e^{-x}\cos 2x + x$$

→ Topic 14 §2; Topic 16 §2; Topic 17 §1

</details>
