# SolidCraft model development

A development workshop for individual CAD models, design analysis, reconstruction and experiments. Qualified reusable models belong in [the stable CAD catalog](https://github.com/brainboxemb/2026-011-02.cad.solidcraft). The reusable analysis engine belongs in [tool.cad.analyzer](https://github.com/brainboxemb/tool.cad.analyzer).

## Model owners

| Design | Purpose |
| --- | --- |
| [Wall Hook](models/wall-hook/) | Native baseline and Forge reconstruction research |
| [HUB75 Center Coupler](models/middle-coupler/) | Complex profile reconstruction |
| [HUB75 wooden display case](models/hub75-wood-frame/) | Complete original five-panel wooden enclosure and assembly research |

Each owner has analysis.yml, README.md and numbered revisions/*.sc. The initial 001-baseline.sc is the exact stable catalog model. Add a new checkpoint such as 002-profile-edit.sc instead of overwriting an accepted checkpoint. Record its parent and purpose in the owner README. Only consecutive checkpoints of the same saved lineage should be compared; unrelated variants need an explicit separate lineage/design decision.

## External software

The single checkout pin is dependencies.repos. In a Python environment:

```sh
python -m pip install vcs2l==1.1.7 PyYAML==6.0.2
mkdir -p ext
vcs import --input dependencies.repos ext
python modules/analyzer-package/build.py --out build/wheel
python -m pip install --no-deps build/wheel/*.whl
```

On Windows use PowerShell New-Item -ItemType Directory -Force ext instead of mkdir -p. For an update, change the exact manifest pin in a PR, reconcile the external checkout to that revision (do not delete local edits), and qualify the installed wheel and all enabled model analyses. CI uses a fresh ext/ checkout. Keep ext/ untracked. The package metadata file records expected wheel version/layout, not a second commit pin.

Set enabled: false in an owner's analysis.yml to omit it from the next build. The local adapter stages numbered native files into the analyzer's existing public analysis/ contract; it does not duplicate its implementation. Main publishes build/main and gh-pages; PRs validate without publishing. For Pages choose Deploy from a branch, gh-pages / (root).

Forge modeling/verification integration is a later step. See docs/plan.md.
