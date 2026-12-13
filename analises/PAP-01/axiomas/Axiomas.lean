-- PAP-01: #print axioms dos 10 itens sorteados, no formal-papers em 91adefe (12/12/2026).
-- Nomes completos tirados dos arquivos (namespace + declaração). A segunda parte procura, só no módulo do
-- item, toda constante cujo nome termina na declaração do catálogo, para não depender do namespace.
import PaperLib.RingTheory.Filtration.BrodmannStability
import PaperLib.LinearAlgebra.Matrix.MagicMatrix
import PaperLib.Combinatorics.Digraph.MeynielExt
import PaperLib.Analysis.TotalPositivity.Density
import PaperLib.Combinatorics.SimpleGraph.LineGraphIsomorphism
import PaperLib.RingTheory.DifferenceRing.RittRaudenbush
import PaperLib.NumberTheory.ContinuedFractions.DiophantineConvergents.LegendreHurwitz
import PaperLib.Analysis.CStarAlgebra.KleineckeShirokov
import PaperLib.NumberTheory.NormalNumber.BorelWallChampernowne.BorelWallChampernowne
import PaperLib.GroupTheory.Solvable.ResiduallySolvable
-- 12/12/2026: o item da posição 11, que entrou como A11 no lugar do item da posição 2
import PaperLib.Computability.TuringDegree.DeltaTwo
-- 12/12/2026 (rodada 2): os itens das posições 12 e 13, que entraram como A12 e A13
import PaperLib.RingTheory.Noncommutative.VRing
import PaperLib.NumberTheory.ArithmeticFunction.ErdosKac
-- 12/12/2026 (rodada 3): os itens das posições 14 e 15, que entraram como A14 e A15
import PaperLib.Analysis.OrthogonalPolynomials.MultipleOrthogonal.SimultaneousQuadrature
import PaperLib.Analysis.Polynomial.GraceSzego
-- 13/12/2026 (rodada 5): os itens das posições 16 e 17, que entraram como A16 e A17
import PaperLib.Statistics.GraphicalModel.ChordalJunctionTreeLaurit.ChordalGraphicalModel
import PaperLib.ModelTheory.Saturation.GoodUltraproduct
-- 13/12/2026 (rodada 5): o item da posição 18, que entra como A18 no lugar do A16
import PaperLib.NumberTheory.NormalNumber.WallWeylChampernowneCope.WallBorelChampernowne

open Lean Elab Command in
elab "#axiomas_item " m:ident s:str : command => do
  let env ← getEnv
  let sfx := s.getString
  let mut achados : Array Name := #[]
  for (n, _) in env.constants.map₁.toList do
    match env.getModuleIdxFor? n with
    | some i =>
      if env.header.moduleNames[i.toNat]! == m.getId then
        let t := n.toString (escape := false)
        if t == sfx || t.endsWith ("." ++ sfx) then achados := achados.push n
    | none => pure ()
  logInfo m!"ITEM {m.getId}::{sfx} -> {achados}"
  for n in achados do
    elabCommand (← `(#print axioms $(mkIdent n)))

#axiomas_item PaperLib.RingTheory.Filtration.BrodmannStability "associatedPrimes_gradedPiece_eventually_constant"
#axiomas_item PaperLib.LinearAlgebra.Matrix.MagicMatrix "IsNatMagic.exists_eq_sum_permMatrix"
#axiomas_item PaperLib.Combinatorics.Digraph.MeynielExt "hasDirectedHamiltonCycle_of_isStronglyConnected_hasMeynielCondition"
#axiomas_item PaperLib.Analysis.TotalPositivity.Density "IsTotallyNonnegRect.exists_seq_isTotallyPositive_tendsto"
#axiomas_item PaperLib.Combinatorics.SimpleGraph.LineGraphIsomorphism "iso_of_lineGraph_iso"
#axiomas_item PaperLib.RingTheory.DifferenceRing.RittRaudenbush "exists_finset_perfectClosure_eq"
#axiomas_item PaperLib.NumberTheory.ContinuedFractions.DiophantineConvergents.LegendreHurwitz "levy_ae_tendsto_log_convergent_den"
#axiomas_item PaperLib.Analysis.CStarAlgebra.KleineckeShirokov "isQuasinilpotent_lie_of_lie_lie_eq_zero"
#axiomas_item PaperLib.NumberTheory.NormalNumber.BorelWallChampernowne.BorelWallChampernowne "pillai_isBorelNormalBase_iff"
#axiomas_item PaperLib.GroupTheory.Solvable.ResiduallySolvable "isResiduallyFiniteSolvable_of_normal_finiteIndex"
#axiomas_item PaperLib.Computability.TuringDegree.DeltaTwo "turingReducible_iterate_jump_iff_exists_iterConverges"
#axiomas_item PaperLib.RingTheory.Noncommutative.VRing "ideal_jacobson_eq_self"
#axiomas_item PaperLib.NumberTheory.ArithmeticFunction.ErdosKac "tendsto_erdosKac_cardDistinctFactors"
#axiomas_item PaperLib.Analysis.OrthogonalPolynomials.MultipleOrthogonal.SimultaneousQuadrature "simultaneousQuad_exact_borges_odd_snd"
#axiomas_item PaperLib.Analysis.Polynomial.GraceSzego "exists_isRoot_eq_neg_mul_of_binomial_szegoComposition"
#axiomas_item PaperLib.Statistics.GraphicalModel.ChordalJunctionTreeLaurit.ChordalGraphicalModel "gaussianGraphical_precisionZero_iff_condIndep"
#axiomas_item PaperLib.ModelTheory.Saturation.GoodUltraproduct "exists_actualization_of_consistent_locallyFinite"
#axiomas_item PaperLib.NumberTheory.NormalNumber.WallWeylChampernowneCope.WallBorelChampernowne "borelTheorem_aeReal_absolutelyNormalAllBases"
