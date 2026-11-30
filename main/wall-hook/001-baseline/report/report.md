# CAD design analysis

Source: model.sc
SHA-256: bf6a012eb397cf808d6561be4a27cc2a4a6462f98ab148d40b6d5dc3b7ff673e
Engine: solidcraft-cli 0.50.0

## Recorded revision information

Designer-maintained metadata (not a measured geometry difference).

| Property | Value |
| --- | --- |
| Revision | 001-baseline |
| Recorded date | 2026-11-29 |
| Parent | None (baseline) |
| Change / purpose | Import exact native baseline from stable CAD catalog for model development. |
| Source repository | brainboxemb/2026-011-02.cad.solidcraft |
| Source commit | 0d2c16932366544ad0dfc330647e9e60d170c967 |
| Source path | main/models/wall-hook/model.sc |
| Native Git blob | 72d9961eef9990259af7875d5e43245dcfa8051c |

## Design overview

| Property | Value |
| --- | --- |
| Bodies | 1 |
| Timeline entries | 12 |
| Sketches | 2 |
| Native parameters | 23 |

**Body: WallHook**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 32 × 15 × 57 |
| Volume (mm³) | 10142.262488640552 |
| Closed | true |

## Feature history — construction outline

Native timeline order. Step numbers are reading order; feature IDs are native references.

| Step | Feature | State | What happens |
| --- | --- | --- | --- |
| 1 | 3 — d1_WallHook__Sharp hook side profile | active | Draw sketch on XZ; 9 captured curves. |
| 2 | 4 — Extrude1 | active | Extrude sketch 3 — new body, 15 mm, symmetric. |
| 3 | 5 — Fillet1 | active | Round selected edges: radius 2 mm. |
| 4 | 6 — d1_WallHook__Sharp triangular gusset window | active | Draw sketch on XZ; 3 captured curves. |
| 5 | 7 — Extrude2 | active | Extrude sketch 6 — cut, 15 mm, symmetric. |
| 6 | 8 — Fillet2 | active | Round selected edges: radius 2 mm. |
| 7 | 9 — Cylinder1 | active | Cylinder cut — radius 4 mm, height 26 mm, axis [1.0,0.0,0.0]. |
| 8 | 10 — Chamfer1 | active | Bevel selected edges: distance 1.5 mm. |
| 9 | 11 — Hole1 | active | Create countersink hole, diameter 4.2 mm, depth 6 mm, at [6.0,0.0,47.0]. |
| 10 | 12 — Hole2 | active | Create countersink hole, diameter 4.2 mm, depth 6 mm, at [0.0,0.0,47.0]. |
| 11 | 13 — Hole3 | active | Create countersink hole, diameter 4.2 mm, depth 6 mm, at [6.0,0.0,17.0]. |
| 12 | 14 — Hole4 | active | Create countersink hole, diameter 4.2 mm, depth 6 mm, at [0.0,0.0,17.0]. |

## Step-by-step construction

### Step 1 — feature 3: d1_WallHook__Sharp hook side profile

Draw sketch on XZ; 9 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Name | XZ |
| Plane / Type | origin |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 3 — captured geometry](sketches/sketch-3.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,0.0,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,0.0,0.0] |
| P1 | back_lower.start | [0.0,0.0] | [0.0,0.0,0.0] |
| P2 | back_lower.end | [6.0,-0.0] | [6.0,0.0,0.0] |
| P3 | diagonal_lower.end | [32.0,-26.0] | [32.0,0.0,26.0] |
| P4 | diagonal_upper.end | [32.0,-42.0] | [32.0,0.0,42.0] |
| P5 | outer_tip_upper.end | [26.0,-42.0] | [26.0,0.0,42.0] |
| P6 | inner_tip_upper.end | [26.0,-32.0] | [26.0,0.0,32.0] |
| P7 | inner_tip_lower.end | [6.0,-32.0] | [6.0,0.0,32.0] |
| P8 | inner_back_corner.end | [6.0,-57.0] | [6.0,0.0,57.0] |
| P9 | back_upper_inner.end | [0.0,-57.0] | [0.0,0.0,57.0] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| back_lower | line | P1 → P2 | false |
| diagonal_lower | line | P2 → P3 | false |
| diagonal_upper | line | P3 → P4 | false |
| outer_tip_upper | line | P4 → P5 | false |
| inner_tip_upper | line | P5 → P6 | false |
| inner_tip_lower | line | P6 → P7 | false |
| inner_back_corner | line | P7 → P8 | false |
| back_upper_inner | line | P8 → P9 | false |
| back_upper_outer | line | P9 → P1 | false |

Solver: solved; remaining DOF: 16.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| coincident | {"id":"k1","name":"Coincident","p":0,"q":1} |


### Step 2 — feature 4: Extrude1

Extrude sketch 3 — new body, 15 mm, symmetric.

State: **active**.

| Property | Captured value |
| --- | --- |
| Result body names | ["WallHook"] |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | symmetric |
| Extent / Distance expression | 15 |
| Operation | new_body |
| Profiles / Type | all |
| Source sketch ID | 3 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d1 | 15 | 15.0 | mm |

### Step 3 — feature 5: Fillet1

Round selected edges: radius 2 mm.

State: **active**.

| Property | Captured value |
| --- | --- |
| Target body | WallHook |
| Component ID | 1 |
| Edges | 9 selectors (exact values in technical context) |
| Radius expression | 2 |
| Turn | auto |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d2 | 2 | 2.0 | mm |

### Step 4 — feature 6: d1_WallHook__Sharp triangular gusset window

Draw sketch on XZ; 3 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Name | XZ |
| Plane / Type | origin |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 6 — captured geometry](sketches/sketch-6.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,0.0,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,0.0,0.0] |
| P1 | window_lower.start | [6.0,-8.485281374238571] | [6.0,0.0,8.485281374238571] |
| P2 | window_lower.end | [23.51471862576143,-26.0] | [23.51471862576143,0.0,26.0] |
| P3 | window_front.end | [6.0,-26.0] | [6.0,0.0,26.0] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| window_lower | line | P1 → P2 | false |
| window_front | line | P2 → P3 | false |
| window_upper | line | P3 → P1 | false |

Solver: solved; remaining DOF: 6.
Captured profiles: 1.


### Step 5 — feature 7: Extrude2

Extrude sketch 6 — cut, 15 mm, symmetric.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | symmetric |
| Extent / Distance expression | 15 |
| Operation | cut |
| Profiles / Type | all |
| Source sketch ID | 6 |
| Target bodies | ["WallHook"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d3 | 15 | 15.0 | mm |

### Step 6 — feature 8: Fillet2

Round selected edges: radius 2 mm.

State: **active**.

| Property | Captured value |
| --- | --- |
| Target body | WallHook |
| Component ID | 1 |
| Edges | 3 selectors (exact values in technical context) |
| Radius expression | 2 |
| Turn | auto |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d4 | 2 | 2.0 | mm |

### Step 7 — feature 9: Cylinder1

Cylinder cut — radius 4 mm, height 26 mm, axis [1.0,0.0,0.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Axis vector | [1.0,0.0,0.0] |
| Base (native XYZ) | [6.0,0.0,17.0] |
| Component ID | 1 |
| Height expression | 26 |
| Operation | cut |
| Participating bodies | ["WallHook"] |
| Radius expression | (8 mm) / 2 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d5 | (8 mm) / 2 | 4.0 | mm |
| Height | d6 | 26 | 26.0 | mm |

### Step 8 — feature 10: Chamfer1

Bevel selected edges: distance 1.5 mm.

State: **active**.

| Property | Captured value |
| --- | --- |
| Target body | WallHook |
| Component ID | 1 |
| Distance expression | 1.5 |
| Edges | 48 selectors (exact values in technical context) |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d7 | 1.5 | 1.5 | mm |

### Step 9 — feature 11: Hole1

Create countersink hole, diameter 4.2 mm, depth 6 mm, at [6.0,0.0,47.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Depth expression | 6 |
| Diameter expression | 4.2 |
| Direction | [-1.0,0.0,0.0] |
| Hole / Countersink angle | 90 |
| Hole / Countersink diameter | 6.2 |
| Hole / Type | countersink |
| Participating bodies | ["WallHook"] |
| Position (native XYZ) | [6.0,0.0,47.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d8 | 4.2 | 4.2 | mm |
| Depth | d9 | 6 | 6.0 | mm |
| Countersink diameter | d10 | 6.2 | 6.2 | mm |
| Countersink angle | d11 | 90 | 90.0 | deg |

### Step 10 — feature 12: Hole2

Create countersink hole, diameter 4.2 mm, depth 6 mm, at [0.0,0.0,47.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Depth expression | 6 |
| Diameter expression | 4.2 |
| Direction | [1.0,0.0,0.0] |
| Hole / Countersink angle | 90 |
| Hole / Countersink diameter | 4.8 |
| Hole / Type | countersink |
| Participating bodies | ["WallHook"] |
| Position (native XYZ) | [0.0,0.0,47.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d12 | 4.2 | 4.2 | mm |
| Depth | d13 | 6 | 6.0 | mm |
| Countersink diameter | d14 | 4.8 | 4.8 | mm |
| Countersink angle | d15 | 90 | 90.0 | deg |

### Step 11 — feature 13: Hole3

Create countersink hole, diameter 4.2 mm, depth 6 mm, at [6.0,0.0,17.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Depth expression | 6 |
| Diameter expression | 4.2 |
| Direction | [-1.0,0.0,0.0] |
| Hole / Countersink angle | 90 |
| Hole / Countersink diameter | 6.2 |
| Hole / Type | countersink |
| Participating bodies | ["WallHook"] |
| Position (native XYZ) | [6.0,0.0,17.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d16 | 4.2 | 4.2 | mm |
| Depth | d17 | 6 | 6.0 | mm |
| Countersink diameter | d18 | 6.2 | 6.2 | mm |
| Countersink angle | d19 | 90 | 90.0 | deg |

### Step 12 — feature 14: Hole4

Create countersink hole, diameter 4.2 mm, depth 6 mm, at [0.0,0.0,17.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Depth expression | 6 |
| Diameter expression | 4.2 |
| Direction | [1.0,0.0,0.0] |
| Hole / Countersink angle | 90 |
| Hole / Countersink diameter | 4.8 |
| Hole / Type | countersink |
| Participating bodies | ["WallHook"] |
| Position (native XYZ) | [0.0,0.0,17.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d20 | 4.2 | 4.2 | mm |
| Depth | d21 | 6 | 6.0 | mm |
| Countersink diameter | d22 | 4.8 | 4.8 | mm |
| Countersink angle | d23 | 90 | 90.0 | deg |

## Explicit construction references

Typed references only; shared body names and adjacent operations are not proof of dependency.

| Consumer feature | Referenced feature | Native field |
| ---: | ---: | --- |
| 4 | 3 | sketch |
| 7 | 6 | sketch |


## Parameters

| Name | Expression | Value | Unit | Uses |
| --- | --- | --- | --- | --- |
| d1 | 15 | 15.0 | mm |  |
| d2 | 2 | 2.0 | mm |  |
| d3 | 15 | 15.0 | mm |  |
| d4 | 2 | 2.0 | mm |  |
| d5 | (8 mm) / 2 | 4.0 | mm |  |
| d6 | 26 | 26.0 | mm |  |
| d7 | 1.5 | 1.5 | mm |  |
| d8 | 4.2 | 4.2 | mm |  |
| d9 | 6 | 6.0 | mm |  |
| d10 | 6.2 | 6.2 | mm |  |
| d11 | 90 | 90.0 | deg |  |
| d12 | 4.2 | 4.2 | mm |  |
| d13 | 6 | 6.0 | mm |  |
| d14 | 4.8 | 4.8 | mm |  |
| d15 | 90 | 90.0 | deg |  |
| d16 | 4.2 | 4.2 | mm |  |
| d17 | 6 | 6.0 | mm |  |
| d18 | 6.2 | 6.2 | mm |  |
| d19 | 90 | 90.0 | deg |  |
| d20 | 4.2 | 4.2 | mm |  |
| d21 | 6 | 6.0 | mm |  |
| d22 | 4.8 | 4.8 | mm |  |
| d23 | 90 | 90.0 | deg |  |

## Bodies

| Name | Volume (mm³) | Faces |
| --- | --- | --- |
| WallHook | 10142.262488640552 | 82 |

## Sketches

| ID | Name | DOF | Status |
| --- | --- | --- | --- |
| 3 | d1_WallHook__Sharp hook side profile | 16 | solved |
| 6 | d1_WallHook__Sharp triangular gusset window | 6 | solved |

## Component definitions

| ID | Name | Owned bodies |
| --- | --- | --- |
| 0 | model |  |
| 1 | WallHook | WallHook |

## Occurrence paths

| Path (IDs) | Component ID | Name | World origin (mm) |
| --- | --- | --- | --- |
| 2 | 1 | WallHook:1 | [0.0, 0.0, 0.0] |

World transforms are derived by composing the native local placement matrices; see assembly.json.

## Repeated design structures

Observed geometric similarities are candidates for shared parameters or patterns, not recovered design intent.

No repeated families recognized in the captured scope.


Skipped eligible operations: 1.
Measured candidate families only; no inferred intent or geometry equivalence. Axis-aligned runs only; rotations, shape reflection and arbitrary direction patterns are not recognized.


## Native pattern evidence

No recognized native pattern evidence in the captured scope.

## Modeling hints

- **d1_WallHook__Sharp hook side profile:** Sketch has 16 remaining degrees of freedom; review whether intentional. (response indexes [1, 16])
- **d1_WallHook__Sharp triangular gusset window:** Sketch has 6 remaining degrees of freedom; review whether intentional. (response indexes [1, 17])

## Scope

Raw evidence is in the capture response files. Response indexes are zero-based global indexes; snapshot.json coverage.evidence_files maps each index to its file and local index. Feature details not requested are unknown. This report does not reconstruct user actions or verify geometric equivalence.
