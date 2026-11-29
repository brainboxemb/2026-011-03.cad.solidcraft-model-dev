# SolidCraft model development

A development workshop for individual CAD models, design analysis, reconstruction and experiments. Qualified reusable models belong in [the stable CAD catalog](https://github.com/brainboxemb/2026-011-02.cad.solidcraft). The reusable analysis engine belongs in [tool.cad.analyzer](https://github.com/brainboxemb/tool.cad.analyzer).

## Initial model owners

| Design | Purpose |
| --- | --- |
| [Wall Hook](analysis/wall-hook/) | Native baseline and Forge reconstruction research |
| [HUB75 Center Coupler](analysis/middle-coupler/) | Native baseline and more complex profile/reconstruction research |

Each owner has a native model.sc or numbered revisions/*.sc, optional analysis.yml and provenance in README.md. Both initial baselines are exact copies from the stable catalog build; no original Forge source is imported.

Set enabled: false in an owner's analysis.yml to omit it from the next build. The installed pinned analyzer generates a visual construction guide, exact technical context, previews and native evidence. Main publishes to build/main and gh-pages; PRs validate without publishing. Use Settings > Pages > Deploy from a branch > gh-pages / (root) to activate the site.

This is based on template.cad.analysis-project. Forge implementation and verification are subsequent model-development steps, not part of this initial analysis workflow. See docs/plan.md.
