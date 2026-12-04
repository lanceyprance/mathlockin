# Q6 tonight: 30-minute lesson

Q6 is two parts: **(a) Lagrange multipliers** and **(b) a second order ODE or IVP**. Both are recipes. Tonight you learn the two recipes, see each once, and try 4 short drills.

Pen and paper. Do every 🧠 before opening the answer.

| Minutes | Do |
|---|---|
| 0–10 | Part 1: Lagrange recipe + drill |
| 10–25 | Part 2: ODE recipe + 3 drills |
| 25–30 | Part 3: the mistake checklist. Then **sleep**. |

---

## Part 1: Lagrange (10 min)

### The recipe

| Step | Write |
|---|---|
| 1 | f = (thing to max/min). g = c (constraint). Two constraints → g₁, g₂. |
| 2 | ∇f, ∇g (and ∇g₂). |
| 3 | One equation per variable: **f_x = λg_x (+ μg₂ₓ)**, same for y, z. Plus the constraints. |
| 4 | **Factor, never divide.** x(y − λ) = 0 ⟹ **Case I** x = 0, **Case II** y = λ. |
| 5 | In each case, use the constraint(s) to get the actual points. |
| 6 | Table: every point and its f value. Biggest = **max**, smallest = **min**. |

**The one trick that unlocks almost every Lagrange question:** look for the equation where a variable multiplies everything, and factor it out. Every case it splits into gives points.

**A simple constraint like z = 1 or x = 2?** Substitute it straight away. The other constraint becomes a circle.

<br>

### Seen once: the sample exam

f = x²yz + 1, with z = 1 and x² + y² + z² = 10.

- Put z = 1: x² + y² = 9.
- x-equation: 2xy = 2μx ⟹ **x(y − μ) = 0**.
- **Case I, x = 0:** y = ±3. f = 1.
- **Case II, y = μ:** the y-equation x² = 2μy gives x² = 2y². Then 3y² = 9, y = ±√3, x² = 6. f = 6y + 1 = 1 ± 6√3.
- **Max 1 + 6√3, min 1 − 6√3.**

<br>

### 🧠 Drill 1 (4 min)

Find the max and min of f = x²y on the ellipse x² + 2y² = 6.

<details><summary>Answer</summary>

∇f = ⟨2xy, x²⟩, ∇g = ⟨2x, 4y⟩.

2xy = 2λx ⟹ **x(y − λ) = 0**. And x² = 4λy.

- **Case I, x = 0:** 2y² = 6, y = ±√3. f = 0.
- **Case II, y = λ:** x² = 4y². Then 4y² + 2y² = 6 ⟹ y = ±1, x = ±2. f = x²y = 4y = ±4.

**Max 4** at (±2, 1). **Min −4** at (±2, −1).

</details>

---

## Part 2: Second order ODEs (15 min)

### The recipe (memorise the order)

**1. Homogeneous part.** ay″ + by′ + cy → **ar² + br + c = 0**.

| Roots | y_h |
|---|---|
| two real r₁, r₂ | C₁e^(r₁x) + C₂e^(r₂x) |
| double r | (C₁ + C₂x)e^(rx) |
| k ± iω | e^(kx)(C₁cos ωx + C₂sin ωx) |

**2. Guess y_p from the right side.**

| Right side has | Guess |
|---|---|
| a number (6) | A |
| a polynomial of degree n (4x + 1, t²) | **all** powers: Ax + B, At² + Bt + C |
| e^(kx) | Ce^(kx) |
| cos βx or sin βx | **both**: D cos βx + E sin βx |
| a sum | add the guesses |

**3. Clash check.** Is any piece of the guess already in y_h?
- Yes (a single root) → multiply **that piece** by x.
- It's a **double** root → multiply by x².

**4. Substitute and match.** Find y_p′ and y_p″, put them in, then match the coefficients of t², t, 1, eᵏˣ, cos, sin.

**5. y = y_h + y_p.**

**6. IVP?** Use y(0) and y′(0) on the **full** y, then solve for C₁, C₂.

<br>

**Fast trick for the e^(kx) clash:** put y = u·e^(kx). Then

$$y'' + by' + cy = e^{kx}\left[u'' + (2k + b)u' + (k^2 + bk + c)u\right]$$

In a clash, the last bracket is 0, so you only solve u″ + (2k + b)u′ = (number). That gives u = Ax.

<br>

### Seen once: the sample exam

y″ + 4y = t² + cos t.

1. r² + 4 = 0 ⟹ r = ±2i ⟹ y_h = c₁cos 2t + c₂sin 2t.
2. Guess At² + Bt + C + D cos t + E sin t.
3. Clash? cos t vs cos 2t: **no**.
4. Matching gives A = 1/4, B = 0, C = −1/8, D = 1/3, E = 0.
5. **y = c₁cos 2t + c₂sin 2t + ¼t² − ⅛ + ⅓cos t.**

<br>

### 🧠 Drill 2 (2 min): roots → y_h

(a) y″ + 2y′ − 8y = 0  (b) y″ + 16y = 0

<details><summary>Answer</summary>

(a) (r + 4)(r − 2) = 0: **y = C₁e^(−4x) + C₂e^(2x)**

(b) r = ±4i (k = 0): **y = C₁cos 4x + C₂sin 4x**

</details>

<br>

### 🧠 Drill 3 (5 min): IVP with a constant right side

Solve y″ − y′ − 6y = 12, y(0) = 0, y′(0) = 0.

<details><summary>Answer</summary>

1. r² − r − 6 = (r − 3)(r + 2): y_h = C₁e^(3x) + C₂e^(−2x).
2. Guess A. No clash. Then −6A = 12, so A = −2.
3. y = C₁e^(3x) + C₂e^(−2x) − 2.
4. y(0): C₁ + C₂ − 2 = 0. y′(0): 3C₁ − 2C₂ = 0. So C₁ = 4/5, C₂ = 6/5.

$$y = \frac45e^{3x} + \frac65e^{-2x} - 2$$

</details>

<br>

### 🧠 Drill 4 (5 min): the double-root clash

Find the general solution of y″ − 4y′ + 4y = 3e^(2x).

<details><summary>Answer</summary>

1. (r − 2)² = 0: **double root 2**. y_h = (C₁ + C₂x)e^(2x).
2. Guess Ce^(2x). Clash: e^(2x) **and** xe^(2x) are both in y_h, so multiply by **x²**: y_p = Cx²e^(2x).
3. Trick with u: k = 2, b = −4, so 2k + b = 0, and the equation is u″ = 3. So u = (3/2)x².

$$y = (C_1 + C_2x)e^{2x} + \frac32x^2e^{2x}$$

</details>

---

## Part 3: The Q6 mistake checklist (5 min)

Read it twice. Then sleep.

**Lagrange**
- ☐ I **factored** (x(y − λ) = 0) instead of dividing by x.
- ☐ I followed **every** case to the end.
- ☐ I put **every** point into f and made a table.
- ☐ I answered with the max and min **values** (and the points).

**ODE**
- ☐ y″ → r², y′ → r, y → 1. Signs copied correctly.
- ☐ Complex roots: k = −b/(2a), ω = √(4ac − b²)/(2a).
- ☐ The polynomial guess has **all** the lower powers (t² → At² + Bt + C).
- ☐ The trig guess has **both** cos and sin.
- ☐ I did the **clash check** before substituting.
- ☐ For an IVP, I used y = y_h + y_p (the full thing) for the conditions.
- ☐ I differentiated y correctly for y′(0), including the y_p part.

Tomorrow morning: [Q6 morning drill](mock/midterm-7.md).
