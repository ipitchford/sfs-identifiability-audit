# Evidence Press page update plan

This directory is a review artefact, not a production page input.
`meta.review.json` intentionally contains null publication URLs and therefore
must not be copied to `papers/sfs-identifiability-audit/meta.json`.

## Additive successor

1. Preserve v0.2.1 and its correction history as historical records.
2. After final approval, reserve a new Zenodo version DOI and create an
   immutable GitHub tag for exactly the approved candidate bytes.
3. Bind the DOI, tag, archive, PDF, dates and hashes into production metadata.
4. Replace the current page body and current metadata with the successor copy,
   while retaining a concise link to the earlier record.
5. Run clean-clone replay, site validation, browser QA, deploy, canonical
   readback and publication-integrity checks.

## Required protocol corrections

- Scholarly creator: `Anonymous`.
- Ian Pitchford appears only as publisher/maintainer in provenance.
- No `media` entries and no YouTube or other personal-channel link.
- Title and all claims say **expected SFS** where that is the proved object.
- Jacobian-null statements are limited to first-order information.
- Joint-SFS language is first-order only.
- The human bottleneck application is lineage context, described as
  model-conditional and actively disputed.
- The page states that producer replay is not independent reproduction,
  specialist review, novelty assessment, peer review or impact evidence.

## Fail-closed production condition

Do not merge or deploy a successor page until all production identity fields
refer to the same immutable release bytes and the final reviewer has approved
the paper, metadata, claim ceiling, attribution and absence of personal media.
