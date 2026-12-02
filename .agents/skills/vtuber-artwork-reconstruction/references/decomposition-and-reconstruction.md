# Decomposition and Reconstruction Reference

## Decomposition matrix fields
`component_id`, `semantic_name`, `source_file`, `status` (original-visible/extracted/reconstructed/placeholder/unavailable), `canvas`, `bounds`, `anchor`, `z_order`, `occluded_by`, `motion_range`, `hidden_area_needed`, `confidence`, `human_review`, `notes`.

## Common component families
Face base; ears/cheeks/nose; eye whites/iris/pupil/highlights/lids/brows per side; mouth interior/lips/teeth/tongue as designed; hair back/base/mid/front/bangs/strands/highlights/accessories; neck; torso/inner clothing/outer panels/collar/sleeves/cuffs; arm segments/hands; belt/jewelry/props; shadows/highlights. Only create a component when distinct artwork supports it or reconstruction is explicitly documented.

## Hidden-area planning
Estimate maximum intended deformation first. Extend fill beneath the covering shape beyond expected movement with a safety margin; record the range and how validated. Hidden pixels need not be stylistically invented: where original references do not reveal content, mark the inferred fill for artist review. Do not extrapolate unique symbols/text without evidence.

## Provenance
Keep source, extracted and reconstructed layers distinguishable in metadata/report. Log person/tool, date, region, reference, operation, assumptions and review status. Generated/inpainted pixels are reconstructed content, never original artwork.
