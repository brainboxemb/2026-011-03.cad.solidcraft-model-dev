# Model development plan

Canonical unfinished-work plan on main.

- #1: initial native analysis and Pages are operational; retain publication checks.
- #3: models/ layout, external analyzer and three native baselines are qualified. Require revision.yml metadata and publish it alongside analysis. Qualify an actual subsequent model revision and comparison, not a fabricated baseline lineage. Keep external version updates explicit and validated. Reusable integration changes should be maintained in the relevant template rather than diverging indefinitely.
- Independently reconstruct Wall Hook in Forge using generated context and versioned API reference; verify against baseline before catalog promotion.
- Center Coupler: use the same approach on its more complex profiles. Report generic analysis gaps to tool.cad.analyzer. Arc drawings are currently incomplete; exact native arc data is retained.
- Wooden display case: inspect component definitions, repeated occurrences and placement; preserve native assembly structure.
- Decide minimal Forge build/verification extension only when needed. No SCons or elaborate infrastructure.
