# Model development boundary

This repository (03) owns exploratory individual design work. Repository 02 owns qualified catalog models; tool.cad.analyzer owns analysis; Forge owns the modeling API; the corresponding verification owner owns geometry verification.

Retain the analysis-project template layout for the initial native design work: one physical owner under analysis/<id>/, with model.sc or explicit numbered revisions and optional analysis.yml. A native baseline is a saved state, not an inferred edit history. Record source catalog build commit and blob identity. Future reconstruction source and validation should remain under the same physical owner; qualify the workflow before extending it.

The pinned public analyzer is installed as a wheel. Simple manual owner selection and a full native analysis build produce Markdown/JSON, sketch diagrams and native previews. Successful main builds publish generated data to build/main and Hugo/Hextra pages to gh-pages with immutable raw links. No SCons or separate CI engine. No generated reports on the source branch.

Main plus temporary branches; no dev/exp lane initially. Transfer qualified work to the catalog deliberately, not by automatic synchronization.
