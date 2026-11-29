import Std

namespace ItalianFilling

/-- The observed plane inner product is a sum over the exterior and hole.
This covers all four possible memberships of the two plane indices. -/
theorem pair_payment (inA inB : Bool) (outside inside : Int)
    (ext : outside = if inA && inB then 0 else 1)
    (fill : inside = if inA && inB then 1 else 0) :
    outside + inside = 1 := by
  cases inA <;> cases inB <;> simp_all

/-- Dropping zeros leaves the alternating sign word. Padding a hole line with
outside zeros therefore preserves its entire word of nonzero entries. -/
def signWord (xs : List Int) := xs.filter (fun x => x != 0)

theorem padding_preserves_signWord (xs : List Int) (r s : Nat) :
    signWord (List.replicate r 0 ++ xs ++ List.replicate s 0) = signWord xs := by
  simp [signWord, List.filter_append]

#print axioms pair_payment
#print axioms padding_preserves_signWord
end ItalianFilling
