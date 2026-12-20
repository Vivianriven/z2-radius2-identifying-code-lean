# Formal Lean 4 Proof: Exact Minimum Density of Radius-2 Identifying Codes on $\mathbb{Z}^2$ is $5/29$

This repository contains a standalone, machine-checked Lean 4 proof that the exact minimum lower density (with respect to centered square windows $Q_N = [-N, N]^2 \cap \mathbb{Z}^2$) of radius-2 identifying codes on the infinite square lattice $\mathbb{Z}^2$ (Manhattan / $L_1$ distance) is $5/29$, and that this minimum is attained.

## Main Result

- **Theorem**: `Arena.Proof.main_solution : Arena.Spec.Target`
- **Specification** (`Arena/Spec.lean`):
  ```lean
  def Target : Prop :=
    IsGLB achievableDensities ((5 : ℝ) / 29) ∧
    sInf achievableDensities = (5 : ℝ) / 29 ∧
    ((5 : ℝ) / 29) ∈ achievableDensities
  ```
  where `achievableDensities` is the set of `lowerDensity C = liminf_{N → ∞} |C ∩ Q_N| / (2N + 1)^2` over **all** subsets `C : Set (ℤ × ℤ)` that are radius-2 identifying codes (no periodicity or existence of ordinary limit is assumed).
- **Attainment**: The Honkala–Lobstein lattice code `C1.code` satisfies ordinary density limit `5/29`, hence both `liminf` and `limsup` equal `5/29`.
- **Kernel axioms**: Only the three standard Lean axioms:
  - `propext`
  - `Classical.choice`
  - `Quot.sound`
  All finite certificate checks (`table_partition`, `leaf_table`) are discharged by kernel reduction (`decide +kernel`), with zero `sorry`, `admit`, `native_decide`, or custom axioms.

## Toolchain & Dependencies

- **Lean 4**: `leanprover/lean4:v4.37.1`
- **Mathlib**: revision `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf`

## Repository Layout

```text
.
├── Arena.lean               # Root library import
├── Arena/
│   ├── Basic.lean           # Shared prelude
│   ├── Spec.lean            # Problem specification (Arena.Spec.Target)
│   ├── Proof.lean           # Complete formal proof and kernel-checked certificate
│   └── Audit.lean           # Type-binding & #print axioms verification module
├── paper/
│   └── Identifying_Codes_Square_Grid.pdf  # Manuscript PDF
├── scripts/
│   └── test.py              # Small standalone sanity checks (Python stdlib)
├── lean-toolchain           # Pinned Lean 4 toolchain
├── lakefile.toml            # Lake project configuration
└── lake-manifest.json       # Pinned dependency manifest
```

## Reproduction

```bash
# 1. Fetch prebuilt Mathlib cache
lake exe cache get

# 2. Build and run the type/axiom audit module
lake build Arena.Audit

# 3. Independently replay the compiled environment with leanchecker
lake env leanchecker Arena.Audit

# 4. Run small Python sanity checks (not a substitute for the Lean proof)
python scripts/test.py
```

## File Integrity (SHA-256)

- `Arena/Spec.lean`: `3bfe884d776846cdc67f19da81fc3b35b208044d3cef6ea55e0be9216366ba7a`
- `Arena/Proof.lean`: `4d2dc0b1311ee10434866855e44465eb738dac704d33453df497c34f7be9005d`
