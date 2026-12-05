# Lagrange Drill

**Q6(a) only.** 9 questions, easiest first, each a different pattern the exam can use. About **40 minutes**. Stop at 40 minutes, even if you're not finished. The exam is today.

**For every question, the same 5 steps:**
1. f = thing to max/min, g = constraint(s).
2. ∇f = λ∇g (+ μ∇g₂): one equation per variable, plus the constraints.
3. **Factor, don't divide** → cases.
4. Each case + constraint → points.
5. Table of f values → max and min.

| Questions | Pattern | Time |
|---|---|---|
| Q1–Q2 | circle, 2 variables | 8 min |
| Q3–Q4 | twists: no max exists / a non-linear f | 8 min |
| Q5 | sphere, 3 variables | 4 min |
| Q6–Q7 | two constraints (sample-exam style) | 12 min |
| Q8–Q9 | word problem / harder | 8 min |

---

## Questions

### Q1. Linear f on a circle — 5 marks

Find the max and min of f = x + 2y subject to x² + y² = 5.

---

### Q2. Product on a circle — 5 marks

Find the max and min of f = xy subject to x² + y² = 8.

---

### Q3. Constraint that isn't compact — 5 marks

Find the minimum of f = x² + y² subject to xy = 4. Is there a maximum?

---

### Q4. Case split on a circle — 10 marks

Find the max and min of f = x² + 2y² − x subject to x² + y² = 1.

---

### Q5. Sphere — 5 marks

Find the max and min of f = x + y − z subject to x² + y² + z² = 12.

---

### Q6. Plane + sphere, sample-exam style — 10 marks

Find the max and min of f = xyz subject to z = 1 and x² + y² + z² = 9.

---

### Q7. Plane + cylinder — 10 marks

Find the max and min of f = x + y + z subject to x² + y² = 2 and x + z = 1.

---

### Q8. Word problem — 10 marks

An open-top box (no lid) must have volume 32 cm³. Find the dimensions that use the least material, and that minimum surface area.

---

### Q9. Highest and lowest point on a circle in space — 10 marks

The plane x + y + z = 0 cuts the sphere x² + y² + z² = 6 in a circle. Find the highest and lowest points (max and min of z) on it.

---

## Answers

<details><summary>Q1 answers</summary>

∇f = ⟨1, 2⟩, ∇g = ⟨2x, 2y⟩.

1 = 2λx, 2 = 2λy ⟹ x = 1/(2λ), y = 1/λ ⟹ **y = 2x**.

Constraint: x² + 4x² = 5 ⟹ x = ±1.

| Point | f |
|---|---|
| (1, 2) | 5 |
| (−1, −2) | −5 |

**Max 5, min −5.**

**Pattern:** linear f → λ can't be 0, so divide to get y in terms of x.

→ Topic 14 §2

</details>

<details><summary>Q2 answers</summary>

∇f = ⟨y, x⟩, ∇g = ⟨2x, 2y⟩.

y = 2λx, x = 2λy.

If x = 0 then y = 0, which isn't on the circle. So x, y ≠ 0, and λ = y/(2x) = x/(2y) ⟹ **x² = y²**.

Constraint: 2x² = 8 ⟹ x = ±2, y = ±2.

| Point | f = xy |
|---|---|
| (2, 2), (−2, −2) | 4 |
| (2, −2), (−2, 2) | −4 |

**Max 4, min −4.**

**Pattern:** "set the two λ's equal" (like notes Ex 7.4).

→ Topic 14 §2

</details>

<details><summary>Q3 answers</summary>

∇f = ⟨2x, 2y⟩, ∇g = ⟨y, x⟩.

2x = λy, 2y = λx. x, y ≠ 0 (since xy = 4). Then λ = 2x/y = 2y/x ⟹ **x² = y²**.

xy = 4 > 0, so x and y have the same sign: y = x, x² = 4.

Points (2, 2), (−2, −2): f = 8.

**Min 8. No max.** xy = 4 is a hyperbola: it isn't bounded, so you can go out along it forever and x² + y² grows without limit.

**Pattern:** a non-compact constraint gives only one of max/min. Say why.

→ Topic 14 §2 (Important Remarks)

</details>

<details><summary>Q4 answers</summary>

∇f = ⟨2x − 1, 4y⟩, ∇g = ⟨2x, 2y⟩.

$$2x - 1 = 2\lambda x \quad (1), \qquad 4y = 2\lambda y \quad (2)$$

(2): 2y(2 − λ) = 0 ⟹ **y = 0 or λ = 2**.

- **Case I, y = 0:** x = ±1. f(1, 0) = 1 − 1 = 0. f(−1, 0) = 1 + 1 = 2.
- **Case II, λ = 2:** (1) gives 2x − 1 = 4x ⟹ x = −1/2. Then y² = 3/4. f = 1/4 + 3/2 + 1/2 = 9/4.

| Point | f |
|---|---|
| (1, 0) | 0 |
| (−1, 0) | 2 |
| (−1/2, ±√3/2) | 9/4 |

**Max 9/4, min 0.**

**Pattern:** factor the simpler equation. Each factor is a case. (Same answer as the hot-plate question, Sheet 4 Q14, on its boundary.)

→ Topic 14 §2; Topic 12 §4

</details>

<details><summary>Q5 answers</summary>

1 = 2λx, 1 = 2λy, −1 = 2λz ⟹ x = y = 1/(2λ), z = −1/(2λ).

Constraint: 3/(4λ²) = 12 ⟹ λ² = 1/16 ⟹ λ = ±1/4.

| Point | f |
|---|---|
| (2, 2, −2) | 6 |
| (−2, −2, 2) | −6 |

**Max 6, min −6.**

→ Topic 14 §2

</details>

<details><summary>Q6 answers</summary>

g₁ = z − 1, g₂ = x² + y² + z² − 9. Put z = 1 straight away: x² + y² = 8.

∇f = ⟨yz, xz, xy⟩ = ⟨y, x, xy⟩ at z = 1.

- x: y = 2μx
- y: x = 2μy
- z: xy = λ + 2μ (only tells you λ: ignore it)

From the first two: x = 2μ(2μx) = 4μ²x ⟹ **x(1 − 4μ²) = 0**.

- x = 0 ⟹ y = 0, which isn't on x² + y² = 8. ✗
- μ = ±1/2 ⟹ y = ±x. Then 2x² = 8 ⟹ x = ±2.

| Point | f = xy |
|---|---|
| (2, 2, 1), (−2, −2, 1) | 4 |
| (2, −2, 1), (−2, 2, 1) | −4 |

**Max 4, min −4.**

**Pattern:** sample exam Q6(a). Substitute the easy constraint, ignore the λ-equation.

→ Topic 14 §3, §4

</details>

<details><summary>Q7 answers</summary>

g₁ = x² + y² (= 2), multiplier μ. g₂ = x + z (= 1), multiplier λ.

∇f = ⟨1, 1, 1⟩, ∇g₁ = ⟨2x, 2y, 0⟩, ∇g₂ = ⟨1, 0, 1⟩.

- x: 1 = 2μx + λ
- y: 1 = 2μy
- z: 1 = λ

z-equation: λ = 1. Then the x-equation gives 2μx = 0. μ ≠ 0 (else the y-equation says 1 = 0), so **x = 0**.

Then y² = 2 ⟹ y = ±√2, and z = 1 − x = 1.

| Point | f |
|---|---|
| (0, √2, 1) | 1 + √2 |
| (0, −√2, 1) | 1 − √2 |

**Max 1 + √2, min 1 − √2.** (Cylinder ∩ plane = ellipse, which is compact.)

**Pattern:** like notes Ex 7.11. Start with the simplest equation (here 1 = λ).

→ Topic 14 §3

</details>

<details><summary>Q8 answers</summary>

Base x × y, height z. No lid.

f = xy + 2xz + 2yz (area), g = xyz = 32.

- x: y + 2z = λyz
- y: x + 2z = λxz
- z: 2x + 2y = λxy

Multiply by x, y, z respectively: xy + 2xz = xy + 2yz = 2xz + 2yz (all equal λxyz).

- First = second ⟹ 2xz = 2yz ⟹ **x = y** (z ≠ 0).
- Second = third ⟹ xy = 2xz ⟹ **y = 2z** (x ≠ 0).

So x = y = 2z. Volume: 4z³ = 32 ⟹ z = 2, x = y = 4.

**Dimensions 4 × 4 × 2 cm. Minimum area = 16 + 16 + 16 = 48 cm².**

**Pattern:** multiply each equation by its own variable so they all equal λ·(product).

→ Topic 14 §5

</details>

<details><summary>Q9 answers</summary>

f = z, g₁ = x + y + z (= 0), g₂ = x² + y² + z² (= 6).

- x: 0 = λ + 2μx
- y: 0 = λ + 2μy
- z: 1 = λ + 2μz

Subtract the first two: 2μ(x − y) = 0. μ ≠ 0 (else λ = 0 and the z-equation says 1 = 0), so **x = y**.

Plane: z = −2x. Sphere: x² + x² + 4x² = 6 ⟹ x = ±1.

| Point | z |
|---|---|
| (−1, −1, 2) | 2 |
| (1, 1, −2) | −2 |

**Highest (−1, −1, 2), lowest (1, 1, −2).**

**Pattern:** subtract two equations to get a factor (x − y).

→ Topic 14 §3

</details>
