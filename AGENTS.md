# Agent guidance

Read docs/handoff.md, docs/architecture.md and the canonical docs/plan.md on main; inspect live branches, issues, PRs and CI. This repository owns individual model development and research, not the stable catalog or generic analyzer. Keep one owner per design in analysis/ using the existing analysis-project template. Keep native baselines and subsequent saved revisions explicit; preserve their provenance. Do not copy the analyzer implementation or the existing catalog Forge implementation when performing a reconstruction experiment.

Use main and temporary issue branches. Generated output belongs on build and gh-pages. Use the simple Analysis workflow and manual enabled flag. No SCons, custom cache or permanent development lanes. Discuss new modeling/verification integration before expanding the template. Engineering documentation in English.
