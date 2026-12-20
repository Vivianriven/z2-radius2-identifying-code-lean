import Arena.Basic
import Mathlib

/-!
# P001 Problem Specification (DRAFT — Awaiting PI Freeze Approval)
Exact minimum density of radius-2 identifying codes on the infinite square grid Z^2.
Pure mathematical statement: contains ZERO assumptions from any candidate proof method.
-/

namespace Arena.Spec

abbrev Point := ℤ × ℤ

def manhattanDist (p q : Point) : ℕ :=
  (p.1 - q.1).natAbs + (p.2 - q.2).natAbs

def ball2 (v : Point) : Set Point :=
  { u : Point | manhattanDist u v ≤ 2 }

def identifyingSet (C : Set Point) (v : Point) : Set Point :=
  C ∩ ball2 v

def IsIdentifying2 (C : Set Point) : Prop :=
  (∀ v : Point, (identifyingSet C v).Nonempty) ∧
  (∀ u v : Point, u ≠ v → identifyingSet C u ≠ identifyingSet C v)

def centeredSquare (N : ℕ) : Finset Point :=
  (Finset.Icc (-(N : ℤ)) (N : ℤ)).product (Finset.Icc (-(N : ℤ)) (N : ℤ))

noncomputable def windowDensity (C : Set Point) (N : ℕ) : ℝ := by
  classical
  exact (((centeredSquare N).filter (fun p => p ∈ C)).card : ℝ) /
    (((2 * N + 1 : ℕ) ^ 2 : ℕ) : ℝ)

noncomputable def lowerDensity (C : Set Point) : ℝ :=
  Filter.liminf (fun N : ℕ => windowDensity C N) Filter.atTop

noncomputable def achievableDensities : Set ℝ :=
  lowerDensity '' { C : Set Point | IsIdentifying2 C }

def Target : Prop :=
  IsGLB achievableDensities ((5 : ℝ) / 29) ∧
  sInf achievableDensities = (5 : ℝ) / 29 ∧
  ((5 : ℝ) / 29) ∈ achievableDensities

end Arena.Spec
