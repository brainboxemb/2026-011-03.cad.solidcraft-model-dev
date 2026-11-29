# Model development boundary

This repository (03) owns exploratory individual design work. Repository 02 owns qualified catalog models; tool.cad.analyzer owns analysis; Forge owns the modeling API; the verification owner owns geometry verification.

One physical owner under models/<id>/ contains analysis.yml, mandatory revision.yml, owner documentation, and ordered immutable native checkpoints in revisions/NNN-name.sc. The initial checkpoint is a native saved baseline, not inferred edit chronology. Each subsequent checkpoint must belong to the same declared lineage. Record ID, parent, recorded date, change summary and optional imported source provenance in revision.yml. Validate the register against actual native files (including disabled owners), enforce linear ordering and validate declared source blob identities. Publish the human-maintained revision history and per-checkpoint metadata in the website, report.md, design-context.md and project manifest; keep this distinct from measured analyzer differences. No duplicate manual README log. Git tracks all files; numbered checkpoints expose explicit model-level revisions for analysis and comparison. Future Forge source and validation stay within the owner.

External analyzer source is imported into ignored ext/analyzer via vcs2l and dependencies.repos. The wheel builder checks the exact checkout and expected package metadata. CI installs the wheel; no source-tree imports or vendoring. Software updates use one commit pin and a qualified PR. Local adapters stage owners into the public analyzer's existing analysis/ project contract; generated site routes remain analyzer-owned.

The simple Analysis workflow builds all enabled owners with native runtime v0.3.8, generates Markdown/JSON, sketch diagrams, previews and diffs. Main publishes immutable evidence under build/main and Hugo/Hextra pages to gh-pages. No SCons or separate CI engine. No generated reports on the source branch.

Main plus temporary branches; no dev/exp lane initially. Transfer qualified work to the catalog deliberately, not by automatic synchronization.

The workflow declares orchestration only. The executable pipeline and publication logic are in named modules/pipeline and modules/pages, propagated from template.cad.analysis-project commit b92ed4e7c2a80568d5a284736d6d253156cbd1ca. See the developer manual for responsibility boundaries. Optional timeline step views are owned by analyzer issue #16; publish their assets using the existing immutable build commit links.
