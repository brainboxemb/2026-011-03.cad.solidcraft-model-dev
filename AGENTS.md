# Agent guidance

Read docs/handoff.md, docs/architecture.md and the canonical docs/plan.md on main; inspect live branches, issues, PRs and CI. This repository owns individual model development and research, not the stable catalog or generic analyzer. Use one physical owner under models/<id>/, and numbered revisions/NNN-name.sc. Do not overwrite or rename an accepted baseline or fabricate a revision lineage. Every native checkpoint must have a mandatory revision.yml entry (ID, parent, recorded date, summary; source provenance for imported baselines). Update the register together with the native file. CI validates completeness and the linear parent chain; the website and portable reports include the metadata. Do not duplicate the revision log in README. New source, reconstruction and validation belong to the same owner.

The software is an external dependency, imported into ignored ext/ using dependencies.repos and vcs2l. Install the wheel from the exact checkout; do not copy analyzer code. Update the pin deliberately in a qualified PR. Keep local integration in modules/. Shared reusable changes belong to the owning tool/template.

Use main and temporary issue branches. Generated output belongs on build and gh-pages. Use the simple Analysis workflow and manual enabled flag. No SCons, custom cache or permanent development lanes. Engineering documentation in English.
