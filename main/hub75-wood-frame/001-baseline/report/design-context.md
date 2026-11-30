# Design reconstruction context

This document describes a saved CAD state, not the original script or edit chronology.
Start with the design overview and step-by-step construction guide. The technical appendix retains exact native records for reconstruction.
Consult the target CAD API separately. Preserve editable history; verify the rebuilt geometry.
Do not invent missing dimensions, constraints, body identities or design intent.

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
| Source path | main/models/hub75-wood-frame/model.sc |
| Native Git blob | f6d05e4916987d26c5ff9e522e7c77567ea5389f |

## Design overview

| Property | Value |
| --- | --- |
| Bodies | 23 |
| Timeline entries | 42 |
| Sketches | 8 |
| Native parameters | 80 |

**Body: Window**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 840 × 4 × 360 |
| Volume (mm³) | 1209600.0 |
| Closed | true |

**Body: GlassStrip**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 844 × 12 × 12 |
| Volume (mm³) | 119808.0 |
| Closed | true |

**Body: GlassStrip (WoodGlassFrame:1/GlassStrip:2)**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 844 × 12 × 12 |
| Volume (mm³) | 119808.00000000001 |
| Closed | true |

**Body: GlassStrip_2**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 12 × 12 × 362 |
| Volume (mm³) | 50400.00000000001 |
| Closed | true |

**Body: GlassStrip_2 (WoodGlassFrame:1/GlassStrip 2:2)**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 12 × 12 × 362 |
| Volume (mm³) | 50400.00000000001 |
| Closed | true |

**Body: CornerBracket**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 72 × 24 × 72 |
| Volume (mm³) | 35136.384483490474 |
| Closed | true |

**Body: CornerBracket (CornerBrackets:1/CornerBracket:2)**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 72 × 24 × 72 |
| Volume (mm³) | 35136.384483490474 |
| Closed | true |

**Body: CornerBracket (CornerBrackets:1/CornerBracket:3)**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 72 × 24 × 72 |
| Volume (mm³) | 35136.38448349049 |
| Closed | true |

**Body: CornerBracket (CornerBrackets:1/CornerBracket:4)**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 72 × 24 × 72 |
| Volume (mm³) | 35136.38448349049 |
| Closed | true |

**Body: CornerBracket (CornerBrackets:1/CornerBracket:5)**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 72 × 24 × 72 |
| Volume (mm³) | 35136.38448349049 |
| Closed | true |

**Body: CornerBracket (CornerBrackets:1/CornerBracket:6)**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 72 × 24 × 72 |
| Volume (mm³) | 35136.38448349049 |
| Closed | true |

**Body: CornerBracket (CornerBrackets:1/CornerBracket:7)**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 72 × 24 × 72 |
| Volume (mm³) | 35136.38448349049 |
| Closed | true |

**Body: CornerBracket (CornerBrackets:1/CornerBracket:8)**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 72 × 24 × 72 |
| Volume (mm³) | 35136.384483490496 |
| Closed | true |

**Body: Board**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 12 × 100 × 362 |
| Volume (mm³) | 434399.99999999994 |
| Closed | true |

**Body: Board (WoodBoxFrame:1/Board:2)**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 12 × 100 × 362 |
| Volume (mm³) | 434399.99999999994 |
| Closed | true |

**Body: Board_2**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 868 × 100 × 12 |
| Volume (mm³) | 1040913.2741228719 |
| Closed | true |

**Body: Board_3**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 868 × 120 × 12 |
| Volume (mm³) | 1249095.9289474466 |
| Closed | true |

**Body: Board_4**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 868 × 9 × 374 |
| Volume (mm³) | 2921688.0 |
| Closed | true |

**Body: Hub75PanelBasic**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 159.7 × 14.5 × 319.71 |
| Volume (mm³) | 740336.4615 |
| Closed | true |

**Body: Hub75PanelBasic (HUB75Panels:1/Hub75PanelBasic:2)**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 159.7 × 14.5 × 319.71 |
| Volume (mm³) | 740336.4615000001 |
| Closed | true |

**Body: Hub75PanelBasic (HUB75Panels:1/Hub75PanelBasic:3)**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 159.7 × 14.5 × 319.71 |
| Volume (mm³) | 740336.4615 |
| Closed | true |

**Body: Hub75PanelBasic (HUB75Panels:1/Hub75PanelBasic:4)**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 159.7 × 14.5 × 319.71 |
| Volume (mm³) | 740336.4615 |
| Closed | true |

**Body: Hub75PanelBasic (HUB75Panels:1/Hub75PanelBasic:5)**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 159.7 × 14.5 × 319.71 |
| Volume (mm³) | 740336.4615000001 |
| Closed | true |

## Feature history — construction outline

Native timeline order. Step numbers are reading order; feature IDs are native references.

| Step | Feature | State | What happens |
| --- | --- | --- | --- |
| 1 | 11 — d1_Hub75PanelBasic__Profile | active | Draw sketch on XZ; 4 captured curves. |
| 2 | 12 — Extrude1 | active | Extrude sketch 11 — new body, 14.5 mm, symmetric. |
| 3 | 19 — Box1 | active | Box new body — length 12 mm, width 100 mm, height 362 mm. |
| 4 | 23 — Box2 | active | Box new body — length 868 mm, width 100 mm, height 12 mm. |
| 5 | 24 — Fillet1 | active | Round selected edges: radius 4 mm. |
| 6 | 27 — Box3 | active | Box new body — length 868 mm, width 120 mm, height 12 mm. |
| 7 | 28 — Fillet2 | active | Round selected edges: radius 4 mm. |
| 8 | 31 — Box4 | active | Box new body — length 868 mm, width 9 mm, height 374 mm. |
| 9 | 34 — d6_CornerBracket__Profile | active | Draw sketch on XZ; 11 captured curves. |
| 10 | 35 — Extrude2 | active | Extrude sketch 34 — new body, 24 mm, symmetric. |
| 11 | 36 — Fillet3 | active | Round selected edges: radius 4 mm. |
| 12 | 37 — Chamfer1 | active | Bevel selected edges: distance 2 mm. |
| 13 | 38 — Chamfer2 | active | Bevel selected edges: distance 0.6 mm. |
| 14 | 39 — d6_CornerBracket__Horizontal tip relief +Y | active | Draw sketch on custom; 3 captured curves. |
| 15 | 40 — Extrude3 | active | Extrude sketch 39 — cut, 4.82843 mm, positive. |
| 16 | 41 — d6_CornerBracket__Horizontal tip relief -Y | active | Draw sketch on custom; 3 captured curves. |
| 17 | 42 — Extrude4 | active | Extrude sketch 41 — cut, 4.82843 mm, negative. |
| 18 | 43 — d6_CornerBracket__Vertical tip relief +Y | active | Draw sketch on custom; 3 captured curves. |
| 19 | 44 — Extrude5 | active | Extrude sketch 43 — cut, 4.82843 mm, positive. |
| 20 | 45 — d6_CornerBracket__Vertical tip relief -Y | active | Draw sketch on custom; 3 captured curves. |
| 21 | 46 — Extrude6 | active | Extrude sketch 45 — cut, 4.82843 mm, negative. |
| 22 | 47 — Hole1 | active | Create simple hole, diameter 10.4 mm, depth 1 mm, at [24.0,0.0,12.0]. |
| 23 | 48 — Hole2 | active | Create countersink hole, diameter 5.4 mm, depth 11 mm, at [24.0,0.0,11.0]. |
| 24 | 49 — Hole3 | active | Create simple hole, diameter 10.8 mm, depth 0.2 mm, at [24.0,0.0,12.0]. |
| 25 | 50 — Hole4 | active | Create simple hole, diameter 5.8 mm, depth 0.2 mm, at [24.0,0.0,0.0]. |
| 26 | 51 — Hole5 | active | Create simple hole, diameter 10.4 mm, depth 1 mm, at [42.0,0.0,12.0]. |
| 27 | 52 — Hole6 | active | Create countersink hole, diameter 5.4 mm, depth 11 mm, at [42.0,0.0,11.0]. |
| 28 | 53 — Hole7 | active | Create simple hole, diameter 10.8 mm, depth 0.2 mm, at [42.0,0.0,12.0]. |
| 29 | 54 — Hole8 | active | Create simple hole, diameter 5.8 mm, depth 0.2 mm, at [42.0,0.0,0.0]. |
| 30 | 55 — Hole9 | active | Create simple hole, diameter 10.4 mm, depth 1 mm, at [-12.0,0.0,-24.0]. |
| 31 | 56 — Hole10 | active | Create countersink hole, diameter 5.4 mm, depth 11 mm, at [-11.0,0.0,-24.0]. |
| 32 | 57 — Hole11 | active | Create simple hole, diameter 10.8 mm, depth 0.2 mm, at [-12.0,0.0,-24.0]. |
| 33 | 58 — Hole12 | active | Create simple hole, diameter 5.8 mm, depth 0.2 mm, at [0.0,0.0,-24.0]. |
| 34 | 59 — Hole13 | active | Create simple hole, diameter 10.4 mm, depth 1 mm, at [-12.0,0.0,-42.0]. |
| 35 | 60 — Hole14 | active | Create countersink hole, diameter 5.4 mm, depth 11 mm, at [-11.0,0.0,-42.0]. |
| 36 | 61 — Hole15 | active | Create simple hole, diameter 10.8 mm, depth 0.2 mm, at [-12.0,0.0,-42.0]. |
| 37 | 62 — Hole16 | active | Create simple hole, diameter 5.8 mm, depth 0.2 mm, at [0.0,0.0,-42.0]. |
| 38 | 72 — d7_GlassStrip__Profile | active | Draw sketch on XZ; 4 captured curves. |
| 39 | 73 — Extrude7 | active | Extrude sketch 72 — new body, 12 mm, positive. |
| 40 | 77 — d8_GlassStrip_2__Profile | active | Draw sketch on XZ; 4 captured curves. |
| 41 | 78 — Extrude8 | active | Extrude sketch 77 — new body, 12 mm, positive. |
| 42 | 82 — Box5 | active | Box new body — length 840 mm, width 4 mm, height 360 mm. |

## Step-by-step construction

### Step 1 — feature 11: d1_Hub75PanelBasic__Profile

Draw sketch on XZ; 4 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 9 |
| Plane / Name | XZ |
| Plane / Type | origin |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,32.25,33.14500000000001] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,32.25,33.14500000000001] |
| P1 | a.start | [-79.85,0.0] | [-79.85,32.25,33.14500000000001] |
| P2 | a.end | [79.85,0.0] | [79.85,32.25,33.14500000000001] |
| P3 | b.end | [79.85,-319.71] | [79.85,32.25,352.855] |
| P4 | c.end | [-79.85,-319.71] | [-79.85,32.25,352.855] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a | line | P1 → P2 | false |
| b | line | P2 → P3 | false |
| c | line | P3 → P4 | false |
| d | line | P4 → P1 | false |

Solver: solved; remaining DOF: 8.
Captured profiles: 1.


### Step 2 — feature 12: Extrude1

Extrude sketch 11 — new body, 14.5 mm, symmetric.

State: **active**.

| Property | Captured value |
| --- | --- |
| Result body names | ["Hub75PanelBasic"] |
| Component ID | 9 |
| Extent / Convention | total_distance |
| Extent / Direction | symmetric |
| Extent / Distance expression | 14.5 |
| Operation | new_body |
| Profiles / Type | all |
| Source sketch ID | 11 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d1 | 14.5 | 14.5 | mm |

### Step 3 — feature 19: Box1

Box new body — length 12 mm, width 100 mm, height 362 mm.

State: **active**.

| Property | Captured value |
| --- | --- |
| Result body names | ["Board"] |
| Component ID | 17 |
| Corner | ["-(frame_wood_thickness / 2)",0.0,0.0] |
| Height expression | opening_height |
| Length | frame_wood_thickness |
| Operation | new_body |
| Width | cabinet_depth |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Length | d2 | frame_wood_thickness | 12.0 | mm |
| Width | d3 | cabinet_depth | 100.0 | mm |
| Height | d4 | opening_height | 362.0 | mm |

### Step 4 — feature 23: Box2

Box new body — length 868 mm, width 100 mm, height 12 mm.

State: **active**.

| Property | Captured value |
| --- | --- |
| Result body names | ["Board_2"] |
| Component ID | 21 |
| Corner | ["-((opening_width + (frame_wood_thickness * 2)) / 2)",0.0,0.0] |
| Height expression | frame_wood_thickness |
| Length | opening_width + (frame_wood_thickness * 2) |
| Operation | new_body |
| Width | cabinet_depth |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Length | d5 | opening_width + (frame_wood_thickness * 2) | 868.0 | mm |
| Width | d6 | cabinet_depth | 100.0 | mm |
| Height | d7 | frame_wood_thickness | 12.0 | mm |

### Step 5 — feature 24: Fillet1

Round selected edges: radius 4 mm.

State: **active**.

| Property | Captured value |
| --- | --- |
| Target body | Board_2 |
| Component ID | 21 |
| Edges | 2 selectors (exact values in technical context) |
| Radius expression | corner_radius |
| Turn | auto |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d8 | corner_radius | 4.0 | mm |

### Step 6 — feature 27: Box3

Box new body — length 868 mm, width 120 mm, height 12 mm.

State: **active**.

| Property | Captured value |
| --- | --- |
| Result body names | ["Board_3"] |
| Component ID | 25 |
| Corner | ["-((opening_width + (frame_wood_thickness * 2)) / 2)",0.0,0.0] |
| Height expression | frame_wood_thickness |
| Length | opening_width + (frame_wood_thickness * 2) |
| Operation | new_body |
| Width | ((cabinet_depth + (panel_wood_thickness)) + (roof_rear_overhang)) - (-(roof_front_overhang)) |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Length | d9 | opening_width + (frame_wood_thickness * 2) | 868.0 | mm |
| Width | d10 | ((cabinet_depth + (panel_wood_thickness)) + (roof_rear_overhang)) - (-(roof_front_overhang)) | 120.0 | mm |
| Height | d11 | frame_wood_thickness | 12.0 | mm |

### Step 7 — feature 28: Fillet2

Round selected edges: radius 4 mm.

State: **active**.

| Property | Captured value |
| --- | --- |
| Target body | Board_3 |
| Component ID | 25 |
| Edges | 2 selectors (exact values in technical context) |
| Radius expression | corner_radius |
| Turn | auto |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d12 | corner_radius | 4.0 | mm |

### Step 8 — feature 31: Box4

Box new body — length 868 mm, width 9 mm, height 374 mm.

State: **active**.

| Property | Captured value |
| --- | --- |
| Result body names | ["Board_4"] |
| Component ID | 29 |
| Corner | ["-((opening_width + (frame_wood_thickness * 2)) / 2)",0.0,0.0] |
| Height expression | frame_wood_thickness + (opening_height) |
| Length | opening_width + (frame_wood_thickness * 2) |
| Operation | new_body |
| Width | panel_wood_thickness |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Length | d13 | opening_width + (frame_wood_thickness * 2) | 868.0 | mm |
| Width | d14 | panel_wood_thickness | 9.0 | mm |
| Height | d15 | frame_wood_thickness + (opening_height) | 374.0 | mm |

### Step 9 — feature 34: d6_CornerBracket__Profile

Draw sketch on XZ; 11 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Plane / Name | XZ |
| Plane / Type | origin |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

| World frame | XYZ |
| --- | --- |
| Origin | [-434.0,12.0,386.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [-434.0,12.0,386.0] |
| P1 | i_corner.start | [0.0,0.0] | [-434.0,12.0,386.0] |
| P2 | i_corner.end | [59.4,0.0] | [-374.6,12.0,386.0] |
| P3 | tip_hor_relief.end | [60.0,-0.6] | [-374.0,12.0,386.6] |
| P4 | o_hor_tip.end | [60.0,-9.0] | [-374.0,12.0,395.0] |
| P5 | o_hor_bevel.end | [57.0,-12.0] | [-377.0,12.0,398.0] |
| P6 | o_hor.end | [-6.0,-12.0] | [-440.0,12.0,398.0] |
| P7 | o_corner.end | [-12.0,-6.0] | [-446.0,12.0,392.0] |
| P8 | o_vert.end | [-12.0,57.0] | [-446.0,12.0,329.0] |
| P9 | o_vert_bevel.end | [-9.0,60.0] | [-443.0,12.0,326.0] |
| P10 | o_vert_end.end | [-0.6,60.0] | [-434.6,12.0,326.0] |
| P11 | tip_vert_relief.end | [0.0,59.4] | [-434.0,12.0,326.6] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| i_corner | line | P1 → P2 | false |
| tip_hor_relief | line | P2 → P3 | false |
| o_hor_tip | line | P3 → P4 | false |
| o_hor_bevel | line | P4 → P5 | false |
| o_hor | line | P5 → P6 | false |
| o_corner | line | P6 → P7 | false |
| o_vert | line | P7 → P8 | false |
| o_vert_bevel | line | P8 → P9 | false |
| o_vert_end | line | P9 → P10 | false |
| tip_vert_relief | line | P10 → P11 | false |
| v_tip | line | P11 → P1 | false |

Solver: solved; remaining DOF: 20.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| coincident | {"id":"k1","name":"Coincident","p":0,"q":1} |


### Step 10 — feature 35: Extrude2

Extrude sketch 34 — new body, 24 mm, symmetric.

State: **active**.

| Property | Captured value |
| --- | --- |
| Result body names | ["CornerBracket"] |
| Component ID | 32 |
| Extent / Convention | total_distance |
| Extent / Direction | symmetric |
| Extent / Distance expression | bracket_width |
| Operation | new_body |
| Profiles / Type | all |
| Source sketch ID | 34 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d16 | bracket_width | 24.0 | mm |

### Step 11 — feature 36: Fillet3

Round selected edges: radius 4 mm.

State: **active**.

| Property | Captured value |
| --- | --- |
| Target body | CornerBracket |
| Component ID | 32 |
| Edges | 1 selectors (exact values in technical context) |
| Radius expression | corner_radius |
| Turn | auto |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d17 | corner_radius | 4.0 | mm |

### Step 12 — feature 37: Chamfer1

Bevel selected edges: distance 2 mm.

State: **active**.

| Property | Captured value |
| --- | --- |
| Target body | CornerBracket |
| Component ID | 32 |
| Distance expression | 2 |
| Edges | 14 selectors (exact values in technical context) |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d18 | 2 | 2.0 | mm |

### Step 13 — feature 38: Chamfer2

Bevel selected edges: distance 0.6 mm.

State: **active**.

| Property | Captured value |
| --- | --- |
| Target body | CornerBracket |
| Component ID | 32 |
| Distance expression | 0.6 |
| Edges | 2 selectors (exact values in technical context) |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d19 | 0.6 | 0.6 | mm |

### Step 14 — feature 39: d6_CornerBracket__Horizontal tip relief +Y

Draw sketch on custom; 3 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Plane / Plane | {"origin":[57.292893218813454,12.707106781186548,0.0],"x_dir":[0.7071067811865476,0.7071067811865475,0.0],"y_dir":[-0.0,0.0,1.0]} |
| Plane / Type | custom |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

| World frame | XYZ |
| --- | --- |
| Origin | [-376.70710678118655,24.707106781186546,386.0] |
| Local u direction | [0.7071067811865476,0.7071067811865475,0.0] |
| Local v direction | [-0.0,0.0,1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [-376.70710678118655,24.707106781186546,386.0] |
| P1 | a.start | [-1.6,-1.0] | [-377.838477631085,23.57573593128807,385.0] |
| P2 | a.end | [1.0,-1.0] | [-376.0,25.414213562373092,385.0] |
| P3 | b.end | [1.0,1.6] | [-376.0,25.414213562373092,387.6] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a | line | P1 → P2 | false |
| b | line | P2 → P3 | false |
| c | line | P3 → P1 | false |

Solver: solved; remaining DOF: 6.
Captured profiles: 1.


### Step 15 — feature 40: Extrude3

Extrude sketch 39 — cut, 4.82843 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | 4.82842712474619 |
| Operation | cut |
| Profiles / Type | all |
| Source sketch ID | 39 |
| Target bodies | ["CornerBracket"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d20 | 4.82842712474619 | 4.82842712475 | mm |

### Step 16 — feature 41: d6_CornerBracket__Horizontal tip relief -Y

Draw sketch on custom; 3 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Plane / Plane | {"origin":[57.292893218813454,-12.707106781186548,0.0],"x_dir":[0.7071067811865476,-0.7071067811865475,0.0],"y_dir":[0.0,0.0,1.0]} |
| Plane / Type | custom |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

| World frame | XYZ |
| --- | --- |
| Origin | [-376.70710678118655,-0.7071067811865479,386.0] |
| Local u direction | [0.7071067811865476,-0.7071067811865475,0.0] |
| Local v direction | [0.0,0.0,1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [-376.70710678118655,-0.7071067811865479,386.0] |
| P1 | a.start | [-1.6,-1.0] | [-377.838477631085,0.4242640687119281,385.0] |
| P2 | a.end | [1.0,-1.0] | [-376.0,-1.4142135623730954,385.0] |
| P3 | b.end | [1.0,1.6] | [-376.0,-1.4142135623730954,387.6] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a | line | P1 → P2 | false |
| b | line | P2 → P3 | false |
| c | line | P3 → P1 | false |

Solver: solved; remaining DOF: 6.
Captured profiles: 1.


### Step 17 — feature 42: Extrude4

Extrude sketch 41 — cut, 4.82843 mm, negative.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Extent / Convention | total_distance |
| Extent / Direction | negative |
| Extent / Distance expression | 4.82842712474619 |
| Operation | cut |
| Profiles / Type | all |
| Source sketch ID | 41 |
| Target bodies | ["CornerBracket"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d21 | 4.82842712474619 | 4.82842712475 | mm |

### Step 18 — feature 43: d6_CornerBracket__Vertical tip relief +Y

Draw sketch on custom; 3 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Plane / Plane | {"origin":[0.0,9.292893218813452,-60.707106781186546],"x_dir":[0.0,0.7071067811865476,-0.7071067811865475],"y_dir":[-1.0,0.0,0.0]} |
| Plane / Type | custom |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

| World frame | XYZ |
| --- | --- |
| Origin | [-434.0,21.292893218813454,325.29289321881345] |
| Local u direction | [0.0,0.7071067811865476,-0.7071067811865475] |
| Local v direction | [-1.0,0.0,0.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [-434.0,21.292893218813454,325.29289321881345] |
| P1 | a.start | [-1.6,-1.0] | [-433.0,20.161522368914977,326.4242640687119] |
| P2 | a.end | [1.0,-1.0] | [-433.0,22.0,324.5857864376269] |
| P3 | b.end | [1.0,1.6] | [-435.6,22.0,324.5857864376269] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a | line | P1 → P2 | false |
| b | line | P2 → P3 | false |
| c | line | P3 → P1 | false |

Solver: solved; remaining DOF: 6.
Captured profiles: 1.


### Step 19 — feature 44: Extrude5

Extrude sketch 43 — cut, 4.82843 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | 4.82842712474619 |
| Operation | cut |
| Profiles / Type | all |
| Source sketch ID | 43 |
| Target bodies | ["CornerBracket"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d22 | 4.82842712474619 | 4.82842712475 | mm |

### Step 20 — feature 45: d6_CornerBracket__Vertical tip relief -Y

Draw sketch on custom; 3 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Plane / Plane | {"origin":[0.0,-9.292893218813452,-60.707106781186546],"x_dir":[0.0,-0.7071067811865476,-0.7071067811865475],"y_dir":[-1.0,0.0,-0.0]} |
| Plane / Type | custom |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

| World frame | XYZ |
| --- | --- |
| Origin | [-434.0,2.707106781186548,325.29289321881345] |
| Local u direction | [0.0,-0.7071067811865476,-0.7071067811865475] |
| Local v direction | [-1.0,0.0,-0.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [-434.0,2.707106781186548,325.29289321881345] |
| P1 | a.start | [-1.6,-1.0] | [-433.0,3.8384776310850244,326.4242640687119] |
| P2 | a.end | [1.0,-1.0] | [-433.0,2.0000000000000004,324.5857864376269] |
| P3 | b.end | [1.0,1.6] | [-435.6,2.0000000000000004,324.5857864376269] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a | line | P1 → P2 | false |
| b | line | P2 → P3 | false |
| c | line | P3 → P1 | false |

Solver: solved; remaining DOF: 6.
Captured profiles: 1.


### Step 21 — feature 46: Extrude6

Extrude sketch 45 — cut, 4.82843 mm, negative.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Extent / Convention | total_distance |
| Extent / Direction | negative |
| Extent / Distance expression | 4.82842712474619 |
| Operation | cut |
| Profiles / Type | all |
| Source sketch ID | 45 |
| Target bodies | ["CornerBracket"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d23 | 4.82842712474619 | 4.82842712475 | mm |

### Step 22 — feature 47: Hole1

Create simple hole, diameter 10.4 mm, depth 1 mm, at [24.0,0.0,12.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Depth expression | 1 |
| Diameter expression | 10.4 |
| Direction | [0.0,0.0,-1.0] |
| Hole / Type | simple |
| Participating bodies | ["CornerBracket"] |
| Position (native XYZ) | [24.0,0.0,12.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d24 | 10.4 | 10.4 | mm |
| Depth | d25 | 1 | 1.0 | mm |

### Step 23 — feature 48: Hole2

Create countersink hole, diameter 5.4 mm, depth 11 mm, at [24.0,0.0,11.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Depth expression | 11 |
| Diameter expression | 5.4 |
| Direction | [0.0,0.0,-1.0] |
| Hole / Countersink angle | 90 |
| Hole / Countersink diameter | 10.4 |
| Hole / Type | countersink |
| Participating bodies | ["CornerBracket"] |
| Position (native XYZ) | [24.0,0.0,11.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d26 | 5.4 | 5.4 | mm |
| Depth | d27 | 11 | 11.0 | mm |
| Countersink diameter | d28 | 10.4 | 10.4 | mm |
| Countersink angle | d29 | 90 | 90.0 | deg |

### Step 24 — feature 49: Hole3

Create simple hole, diameter 10.8 mm, depth 0.2 mm, at [24.0,0.0,12.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Depth expression | 0.2 |
| Diameter expression | 10.8 |
| Direction | [0.0,0.0,-1.0] |
| Hole / Type | simple |
| Participating bodies | ["CornerBracket"] |
| Position (native XYZ) | [24.0,0.0,12.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d30 | 10.8 | 10.8 | mm |
| Depth | d31 | 0.2 | 0.2 | mm |

### Step 25 — feature 50: Hole4

Create simple hole, diameter 5.8 mm, depth 0.2 mm, at [24.0,0.0,0.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Depth expression | 0.2 |
| Diameter expression | 5.800000000000001 |
| Direction | [0.0,0.0,1.0] |
| Hole / Type | simple |
| Participating bodies | ["CornerBracket"] |
| Position (native XYZ) | [24.0,0.0,0.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d32 | 5.800000000000001 | 5.8 | mm |
| Depth | d33 | 0.2 | 0.2 | mm |

### Step 26 — feature 51: Hole5

Create simple hole, diameter 10.4 mm, depth 1 mm, at [42.0,0.0,12.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Depth expression | 1 |
| Diameter expression | 10.4 |
| Direction | [0.0,0.0,-1.0] |
| Hole / Type | simple |
| Participating bodies | ["CornerBracket"] |
| Position (native XYZ) | [42.0,0.0,12.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d34 | 10.4 | 10.4 | mm |
| Depth | d35 | 1 | 1.0 | mm |

### Step 27 — feature 52: Hole6

Create countersink hole, diameter 5.4 mm, depth 11 mm, at [42.0,0.0,11.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Depth expression | 11 |
| Diameter expression | 5.4 |
| Direction | [0.0,0.0,-1.0] |
| Hole / Countersink angle | 90 |
| Hole / Countersink diameter | 10.4 |
| Hole / Type | countersink |
| Participating bodies | ["CornerBracket"] |
| Position (native XYZ) | [42.0,0.0,11.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d36 | 5.4 | 5.4 | mm |
| Depth | d37 | 11 | 11.0 | mm |
| Countersink diameter | d38 | 10.4 | 10.4 | mm |
| Countersink angle | d39 | 90 | 90.0 | deg |

### Step 28 — feature 53: Hole7

Create simple hole, diameter 10.8 mm, depth 0.2 mm, at [42.0,0.0,12.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Depth expression | 0.2 |
| Diameter expression | 10.8 |
| Direction | [0.0,0.0,-1.0] |
| Hole / Type | simple |
| Participating bodies | ["CornerBracket"] |
| Position (native XYZ) | [42.0,0.0,12.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d40 | 10.8 | 10.8 | mm |
| Depth | d41 | 0.2 | 0.2 | mm |

### Step 29 — feature 54: Hole8

Create simple hole, diameter 5.8 mm, depth 0.2 mm, at [42.0,0.0,0.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Depth expression | 0.2 |
| Diameter expression | 5.800000000000001 |
| Direction | [0.0,0.0,1.0] |
| Hole / Type | simple |
| Participating bodies | ["CornerBracket"] |
| Position (native XYZ) | [42.0,0.0,0.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d42 | 5.800000000000001 | 5.8 | mm |
| Depth | d43 | 0.2 | 0.2 | mm |

### Step 30 — feature 55: Hole9

Create simple hole, diameter 10.4 mm, depth 1 mm, at [-12.0,0.0,-24.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Depth expression | 1 |
| Diameter expression | 10.4 |
| Direction | [1.0,0.0,0.0] |
| Hole / Type | simple |
| Participating bodies | ["CornerBracket"] |
| Position (native XYZ) | [-12.0,0.0,-24.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d44 | 10.4 | 10.4 | mm |
| Depth | d45 | 1 | 1.0 | mm |

### Step 31 — feature 56: Hole10

Create countersink hole, diameter 5.4 mm, depth 11 mm, at [-11.0,0.0,-24.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Depth expression | 11 |
| Diameter expression | 5.4 |
| Direction | [1.0,0.0,0.0] |
| Hole / Countersink angle | 90 |
| Hole / Countersink diameter | 10.4 |
| Hole / Type | countersink |
| Participating bodies | ["CornerBracket"] |
| Position (native XYZ) | [-11.0,0.0,-24.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d46 | 5.4 | 5.4 | mm |
| Depth | d47 | 11 | 11.0 | mm |
| Countersink diameter | d48 | 10.4 | 10.4 | mm |
| Countersink angle | d49 | 90 | 90.0 | deg |

### Step 32 — feature 57: Hole11

Create simple hole, diameter 10.8 mm, depth 0.2 mm, at [-12.0,0.0,-24.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Depth expression | 0.2 |
| Diameter expression | 10.8 |
| Direction | [1.0,0.0,0.0] |
| Hole / Type | simple |
| Participating bodies | ["CornerBracket"] |
| Position (native XYZ) | [-12.0,0.0,-24.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d50 | 10.8 | 10.8 | mm |
| Depth | d51 | 0.2 | 0.2 | mm |

### Step 33 — feature 58: Hole12

Create simple hole, diameter 5.8 mm, depth 0.2 mm, at [0.0,0.0,-24.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Depth expression | 0.2 |
| Diameter expression | 5.800000000000001 |
| Direction | [-1.0,0.0,0.0] |
| Hole / Type | simple |
| Participating bodies | ["CornerBracket"] |
| Position (native XYZ) | [0.0,0.0,-24.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d52 | 5.800000000000001 | 5.8 | mm |
| Depth | d53 | 0.2 | 0.2 | mm |

### Step 34 — feature 59: Hole13

Create simple hole, diameter 10.4 mm, depth 1 mm, at [-12.0,0.0,-42.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Depth expression | 1 |
| Diameter expression | 10.4 |
| Direction | [1.0,0.0,0.0] |
| Hole / Type | simple |
| Participating bodies | ["CornerBracket"] |
| Position (native XYZ) | [-12.0,0.0,-42.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d54 | 10.4 | 10.4 | mm |
| Depth | d55 | 1 | 1.0 | mm |

### Step 35 — feature 60: Hole14

Create countersink hole, diameter 5.4 mm, depth 11 mm, at [-11.0,0.0,-42.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Depth expression | 11 |
| Diameter expression | 5.4 |
| Direction | [1.0,0.0,0.0] |
| Hole / Countersink angle | 90 |
| Hole / Countersink diameter | 10.4 |
| Hole / Type | countersink |
| Participating bodies | ["CornerBracket"] |
| Position (native XYZ) | [-11.0,0.0,-42.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d56 | 5.4 | 5.4 | mm |
| Depth | d57 | 11 | 11.0 | mm |
| Countersink diameter | d58 | 10.4 | 10.4 | mm |
| Countersink angle | d59 | 90 | 90.0 | deg |

### Step 36 — feature 61: Hole15

Create simple hole, diameter 10.8 mm, depth 0.2 mm, at [-12.0,0.0,-42.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Depth expression | 0.2 |
| Diameter expression | 10.8 |
| Direction | [1.0,0.0,0.0] |
| Hole / Type | simple |
| Participating bodies | ["CornerBracket"] |
| Position (native XYZ) | [-12.0,0.0,-42.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d60 | 10.8 | 10.8 | mm |
| Depth | d61 | 0.2 | 0.2 | mm |

### Step 37 — feature 62: Hole16

Create simple hole, diameter 5.8 mm, depth 0.2 mm, at [0.0,0.0,-42.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 32 |
| Depth expression | 0.2 |
| Diameter expression | 5.800000000000001 |
| Direction | [-1.0,0.0,0.0] |
| Hole / Type | simple |
| Participating bodies | ["CornerBracket"] |
| Position (native XYZ) | [0.0,0.0,-42.0] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Diameter | d62 | 5.800000000000001 | 5.8 | mm |
| Depth | d63 | 0.2 | 0.2 | mm |

### Step 38 — feature 72: d7_GlassStrip__Profile

Draw sketch on XZ; 4 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 70 |
| Plane / Name | XZ |
| Plane / Type | origin |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,0.0,12.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,0.0,12.0] |
| P1 | p1 | [-422.0,0.0] | [-422.0,0.0,12.0] |
| P2 | p2 | [422.0,0.0] | [422.0,0.0,12.0] |
| P3 | p3 | [410.0,-12.0] | [410.0,0.0,24.0] |
| P4 | p4 | [-410.0,-12.0] | [-410.0,0.0,24.0] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a | line | P1 → P2 | false |
| b | line | P2 → P3 | false |
| c | line | P3 → P4 | false |
| d | line | P4 → P1 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.


### Step 39 — feature 73: Extrude7

Extrude sketch 72 — new body, 12 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Result body names | ["GlassStrip"] |
| Component ID | 70 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | glazing_wood_depth |
| Operation | new_body |
| Profiles / Type | all |
| Source sketch ID | 72 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d64 | glazing_wood_depth | 12.0 | mm |

### Step 40 — feature 77: d8_GlassStrip_2__Profile

Draw sketch on XZ; 4 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 75 |
| Plane / Name | XZ |
| Plane / Type | origin |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

| World frame | XYZ |
| --- | --- |
| Origin | [-422.0,0.0,193.0] |
| Local u direction | [6.123233995736766e-17,0.0,-1.0] |
| Local v direction | [-1.0,0.0,-6.123233995736766e-17] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [-422.0,0.0,193.0] |
| P1 | p1 | [-181.0,0.0] | [-422.0,0.0,374.0] |
| P2 | p2 | [181.0,0.0] | [-422.0,0.0,12.0] |
| P3 | p3 | [169.0,-12.0] | [-410.0,0.0,24.0] |
| P4 | p4 | [-169.0,-12.0] | [-410.0,0.0,362.0] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a | line | P1 → P2 | false |
| b | line | P2 → P3 | false |
| c | line | P3 → P4 | false |
| d | line | P4 → P1 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.


### Step 41 — feature 78: Extrude8

Extrude sketch 77 — new body, 12 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Result body names | ["GlassStrip_2"] |
| Component ID | 75 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | glazing_wood_depth |
| Operation | new_body |
| Profiles / Type | all |
| Source sketch ID | 77 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d65 | glazing_wood_depth | 12.0 | mm |

### Step 42 — feature 82: Box5

Box new body — length 840 mm, width 4 mm, height 360 mm.

State: **active**.

| Property | Captured value |
| --- | --- |
| Result body names | ["Window"] |
| Component ID | 80 |
| Corner | [-420.0,"glazing_wood_depth","frame_wood_thickness + ((opening_height - 360 mm) / 2)"] |
| Height expression | 360 |
| Length | 840 |
| Operation | new_body |
| Width | 4 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Length | d66 | 840 | 840.0 | mm |
| Width | d67 | 4 | 4.0 | mm |
| Height | d68 | 360 | 360.0 | mm |

## Explicit construction references

Typed references only; shared body names and adjacent operations are not proof of dependency.

| Consumer feature | Referenced feature | Native field |
| ---: | ---: | --- |
| 12 | 11 | sketch |
| 35 | 34 | sketch |
| 40 | 39 | sketch |
| 42 | 41 | sketch |
| 44 | 43 | sketch |
| 46 | 45 | sketch |
| 73 | 72 | sketch |
| 78 | 77 | sketch |

## Repeated design structures

Observed geometric similarities are candidates for shared parameters or patterns, not recovered design intent.

No repeated families recognized in the captured scope.


Skipped eligible operations: 4.
Measured candidate families only; no inferred intent or geometry equivalence. Axis-aligned runs only; rotations, shape reflection and arbitrary direction patterns are not recognized.

## Technical appendix

The following records preserve exact captured definitions and selectors. Read the guide above first.

### Source and coverage

Source identity and document units:

~~~json
{
  "captured_feature_ids": [
    11,
    12,
    19,
    23,
    24,
    27,
    28,
    31,
    34,
    35,
    36,
    37,
    38,
    39,
    40,
    41,
    42,
    43,
    44,
    45,
    46,
    47,
    48,
    49,
    50,
    51,
    52,
    53,
    54,
    55,
    56,
    57,
    58,
    59,
    60,
    61,
    62,
    72,
    73,
    77,
    78,
    82
  ],
  "captured_sketch_ids": [
    11,
    34,
    39,
    41,
    43,
    45,
    72,
    77
  ],
  "marker": 42,
  "scope": "automatic",
  "source": {
    "engine": "solidcraft",
    "name": "model.sc",
    "sha256": "67e260c39f2d5fd3bab75a3b02f132dfe589e551d639d082b1b53f133f99934b",
    "version": "solidcraft-cli 0.50.0"
  },
  "units": "mm"
}
~~~

## Parameters

Native expressions and evaluated values are distinct. Equal numbers do not establish a shared parameter.
The native uses/used_by fields are the reported expression dependencies.

Parameter records:

~~~json
[
  {"comment": "", "display_value": 12.0, "error": null, "expression": "12", "favorite": false, "name": "frame_wood_thickness", "source": "user", "unit": "mm", "used_by": ["d11", "d13", "d15", "d2", "d5", "d7", "d9"], "uses": [], "value": 12.0},
  {"comment": "", "display_value": 100.0, "error": null, "expression": "100", "favorite": false, "name": "cabinet_depth", "source": "user", "unit": "mm", "used_by": ["d10", "d3", "d6"], "uses": [], "value": 100.0},
  {"comment": "", "display_value": 362.0, "error": null, "expression": "362", "favorite": false, "name": "opening_height", "source": "user", "unit": "mm", "used_by": ["d15", "d4", "Feature:d8_GlassStrip_2__Profile"], "uses": [], "value": 362.0},
  {"comment": "", "display_value": 844.0, "error": null, "expression": "844", "favorite": false, "name": "opening_width", "source": "user", "unit": "mm", "used_by": ["d13", "d5", "d9", "Feature:d7_GlassStrip__Profile"], "uses": [], "value": 844.0},
  {"comment": "", "display_value": 4.0, "error": null, "expression": "4", "favorite": false, "name": "corner_radius", "source": "user", "unit": "mm", "used_by": ["d12", "d17", "d8"], "uses": [], "value": 4.0},
  {"comment": "", "display_value": 9.0, "error": null, "expression": "9", "favorite": false, "name": "panel_wood_thickness", "source": "user", "unit": "mm", "used_by": ["d10", "d14"], "uses": [], "value": 9.0},
  {"comment": "", "display_value": 1.0, "error": null, "expression": "1", "favorite": false, "name": "roof_rear_overhang", "source": "user", "unit": "mm", "used_by": ["d10"], "uses": [], "value": 1.0},
  {"comment": "", "display_value": 10.0, "error": null, "expression": "10", "favorite": false, "name": "roof_front_overhang", "source": "user", "unit": "mm", "used_by": ["d10"], "uses": [], "value": 10.0},
  {"comment": "", "display_value": 24.0, "error": null, "expression": "24", "favorite": false, "name": "bracket_width", "source": "user", "unit": "mm", "used_by": ["d16"], "uses": [], "value": 24.0},
  {"comment": "", "display_value": 12.0, "error": null, "expression": "12", "favorite": false, "name": "glazing_wood_depth", "source": "user", "unit": "mm", "used_by": ["d64", "d65"], "uses": [], "value": 12.0},
  {"comment": "", "display_value": 12.0, "error": null, "expression": "12", "favorite": false, "name": "glazing_wood_width", "source": "user", "unit": "mm", "used_by": ["Feature:d7_GlassStrip__Profile", "Feature:d8_GlassStrip_2__Profile"], "uses": [], "value": 12.0},
  {"comment": "", "display_value": 25.0, "error": null, "expression": "25 mm", "favorite": false, "name": "panel_recess_depth", "source": "user", "unit": "mm", "used_by": [], "uses": [], "value": 25.0},
  {"comment": "", "display_value": 14.5, "error": null, "expression": "14.5", "favorite": false, "feature": "Extrude1", "input": "Distance", "name": "d1", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 14.5},
  {"comment": "", "display_value": 12.0, "error": null, "expression": "frame_wood_thickness", "favorite": false, "feature": "Box1", "input": "Length", "name": "d2", "source": "feature", "unit": "mm", "used_by": [], "uses": ["frame_wood_thickness"], "value": 12.0},
  {"comment": "", "display_value": 100.0, "error": null, "expression": "cabinet_depth", "favorite": false, "feature": "Box1", "input": "Width", "name": "d3", "source": "feature", "unit": "mm", "used_by": [], "uses": ["cabinet_depth"], "value": 100.0},
  {"comment": "", "display_value": 362.0, "error": null, "expression": "opening_height", "favorite": false, "feature": "Box1", "input": "Height", "name": "d4", "source": "feature", "unit": "mm", "used_by": [], "uses": ["opening_height"], "value": 362.0},
  {"comment": "", "display_value": 868.0, "error": null, "expression": "opening_width + (frame_wood_thickness * 2)", "favorite": false, "feature": "Box2", "input": "Length", "name": "d5", "source": "feature", "unit": "mm", "used_by": [], "uses": ["opening_width", "frame_wood_thickness"], "value": 868.0},
  {"comment": "", "display_value": 100.0, "error": null, "expression": "cabinet_depth", "favorite": false, "feature": "Box2", "input": "Width", "name": "d6", "source": "feature", "unit": "mm", "used_by": [], "uses": ["cabinet_depth"], "value": 100.0},
  {"comment": "", "display_value": 12.0, "error": null, "expression": "frame_wood_thickness", "favorite": false, "feature": "Box2", "input": "Height", "name": "d7", "source": "feature", "unit": "mm", "used_by": [], "uses": ["frame_wood_thickness"], "value": 12.0},
  {"comment": "", "display_value": 4.0, "error": null, "expression": "corner_radius", "favorite": false, "feature": "Fillet1", "input": "Radius", "name": "d8", "source": "feature", "unit": "mm", "used_by": [], "uses": ["corner_radius"], "value": 4.0},
  {"comment": "", "display_value": 868.0, "error": null, "expression": "opening_width + (frame_wood_thickness * 2)", "favorite": false, "feature": "Box3", "input": "Length", "name": "d9", "source": "feature", "unit": "mm", "used_by": [], "uses": ["opening_width", "frame_wood_thickness"], "value": 868.0},
  {"comment": "", "display_value": 120.0, "error": null, "expression": "((cabinet_depth + (panel_wood_thickness)) + (roof_rear_overhang)) - (-(roof_front_overhang))", "favorite": false, "feature": "Box3", "input": "Width", "name": "d10", "source": "feature", "unit": "mm", "used_by": [], "uses": ["cabinet_depth", "panel_wood_thickness", "roof_rear_overhang", "roof_front_overhang"], "value": 120.0},
  {"comment": "", "display_value": 12.0, "error": null, "expression": "frame_wood_thickness", "favorite": false, "feature": "Box3", "input": "Height", "name": "d11", "source": "feature", "unit": "mm", "used_by": [], "uses": ["frame_wood_thickness"], "value": 12.0},
  {"comment": "", "display_value": 4.0, "error": null, "expression": "corner_radius", "favorite": false, "feature": "Fillet2", "input": "Radius", "name": "d12", "source": "feature", "unit": "mm", "used_by": [], "uses": ["corner_radius"], "value": 4.0},
  {"comment": "", "display_value": 868.0, "error": null, "expression": "opening_width + (frame_wood_thickness * 2)", "favorite": false, "feature": "Box4", "input": "Length", "name": "d13", "source": "feature", "unit": "mm", "used_by": [], "uses": ["opening_width", "frame_wood_thickness"], "value": 868.0},
  {"comment": "", "display_value": 9.0, "error": null, "expression": "panel_wood_thickness", "favorite": false, "feature": "Box4", "input": "Width", "name": "d14", "source": "feature", "unit": "mm", "used_by": [], "uses": ["panel_wood_thickness"], "value": 9.0},
  {"comment": "", "display_value": 374.0, "error": null, "expression": "frame_wood_thickness + (opening_height)", "favorite": false, "feature": "Box4", "input": "Height", "name": "d15", "source": "feature", "unit": "mm", "used_by": [], "uses": ["frame_wood_thickness", "opening_height"], "value": 374.0},
  {"comment": "", "display_value": 24.0, "error": null, "expression": "bracket_width", "favorite": false, "feature": "Extrude2", "input": "Distance", "name": "d16", "source": "feature", "unit": "mm", "used_by": [], "uses": ["bracket_width"], "value": 24.0},
  {"comment": "", "display_value": 4.0, "error": null, "expression": "corner_radius", "favorite": false, "feature": "Fillet3", "input": "Radius", "name": "d17", "source": "feature", "unit": "mm", "used_by": [], "uses": ["corner_radius"], "value": 4.0},
  {"comment": "", "display_value": 2.0, "error": null, "expression": "2", "favorite": false, "feature": "Chamfer1", "input": "Distance", "name": "d18", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 2.0},
  {"comment": "", "display_value": 0.6, "error": null, "expression": "0.6", "favorite": false, "feature": "Chamfer2", "input": "Distance", "name": "d19", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 0.6},
  {"comment": "", "display_value": 4.82842712475, "error": null, "expression": "4.82842712474619", "favorite": false, "feature": "Extrude3", "input": "Distance", "name": "d20", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 4.82842712475},
  {"comment": "", "display_value": 4.82842712475, "error": null, "expression": "4.82842712474619", "favorite": false, "feature": "Extrude4", "input": "Distance", "name": "d21", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 4.82842712475},
  {"comment": "", "display_value": 4.82842712475, "error": null, "expression": "4.82842712474619", "favorite": false, "feature": "Extrude5", "input": "Distance", "name": "d22", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 4.82842712475},
  {"comment": "", "display_value": 4.82842712475, "error": null, "expression": "4.82842712474619", "favorite": false, "feature": "Extrude6", "input": "Distance", "name": "d23", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 4.82842712475},
  {"comment": "", "display_value": 10.4, "error": null, "expression": "10.4", "favorite": false, "feature": "Hole1", "input": "Diameter", "name": "d24", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 10.4},
  {"comment": "", "display_value": 1.0, "error": null, "expression": "1", "favorite": false, "feature": "Hole1", "input": "Depth", "name": "d25", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 1.0},
  {"comment": "", "display_value": 5.4, "error": null, "expression": "5.4", "favorite": false, "feature": "Hole2", "input": "Diameter", "name": "d26", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 5.4},
  {"comment": "", "display_value": 11.0, "error": null, "expression": "11", "favorite": false, "feature": "Hole2", "input": "Depth", "name": "d27", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 11.0},
  {"comment": "", "display_value": 10.4, "error": null, "expression": "10.4", "favorite": false, "feature": "Hole2", "input": "Countersink diameter", "name": "d28", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 10.4},
  {"comment": "", "display_value": 90.0, "error": null, "expression": "90", "favorite": false, "feature": "Hole2", "input": "Countersink angle", "name": "d29", "source": "feature", "unit": "deg", "used_by": [], "uses": [], "value": 90.0},
  {"comment": "", "display_value": 10.8, "error": null, "expression": "10.8", "favorite": false, "feature": "Hole3", "input": "Diameter", "name": "d30", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 10.8},
  {"comment": "", "display_value": 0.2, "error": null, "expression": "0.2", "favorite": false, "feature": "Hole3", "input": "Depth", "name": "d31", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 0.2},
  {"comment": "", "display_value": 5.8, "error": null, "expression": "5.800000000000001", "favorite": false, "feature": "Hole4", "input": "Diameter", "name": "d32", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 5.8},
  {"comment": "", "display_value": 0.2, "error": null, "expression": "0.2", "favorite": false, "feature": "Hole4", "input": "Depth", "name": "d33", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 0.2},
  {"comment": "", "display_value": 10.4, "error": null, "expression": "10.4", "favorite": false, "feature": "Hole5", "input": "Diameter", "name": "d34", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 10.4},
  {"comment": "", "display_value": 1.0, "error": null, "expression": "1", "favorite": false, "feature": "Hole5", "input": "Depth", "name": "d35", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 1.0},
  {"comment": "", "display_value": 5.4, "error": null, "expression": "5.4", "favorite": false, "feature": "Hole6", "input": "Diameter", "name": "d36", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 5.4},
  {"comment": "", "display_value": 11.0, "error": null, "expression": "11", "favorite": false, "feature": "Hole6", "input": "Depth", "name": "d37", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 11.0},
  {"comment": "", "display_value": 10.4, "error": null, "expression": "10.4", "favorite": false, "feature": "Hole6", "input": "Countersink diameter", "name": "d38", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 10.4},
  {"comment": "", "display_value": 90.0, "error": null, "expression": "90", "favorite": false, "feature": "Hole6", "input": "Countersink angle", "name": "d39", "source": "feature", "unit": "deg", "used_by": [], "uses": [], "value": 90.0},
  {"comment": "", "display_value": 10.8, "error": null, "expression": "10.8", "favorite": false, "feature": "Hole7", "input": "Diameter", "name": "d40", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 10.8},
  {"comment": "", "display_value": 0.2, "error": null, "expression": "0.2", "favorite": false, "feature": "Hole7", "input": "Depth", "name": "d41", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 0.2},
  {"comment": "", "display_value": 5.8, "error": null, "expression": "5.800000000000001", "favorite": false, "feature": "Hole8", "input": "Diameter", "name": "d42", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 5.8},
  {"comment": "", "display_value": 0.2, "error": null, "expression": "0.2", "favorite": false, "feature": "Hole8", "input": "Depth", "name": "d43", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 0.2},
  {"comment": "", "display_value": 10.4, "error": null, "expression": "10.4", "favorite": false, "feature": "Hole9", "input": "Diameter", "name": "d44", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 10.4},
  {"comment": "", "display_value": 1.0, "error": null, "expression": "1", "favorite": false, "feature": "Hole9", "input": "Depth", "name": "d45", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 1.0},
  {"comment": "", "display_value": 5.4, "error": null, "expression": "5.4", "favorite": false, "feature": "Hole10", "input": "Diameter", "name": "d46", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 5.4},
  {"comment": "", "display_value": 11.0, "error": null, "expression": "11", "favorite": false, "feature": "Hole10", "input": "Depth", "name": "d47", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 11.0},
  {"comment": "", "display_value": 10.4, "error": null, "expression": "10.4", "favorite": false, "feature": "Hole10", "input": "Countersink diameter", "name": "d48", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 10.4},
  {"comment": "", "display_value": 90.0, "error": null, "expression": "90", "favorite": false, "feature": "Hole10", "input": "Countersink angle", "name": "d49", "source": "feature", "unit": "deg", "used_by": [], "uses": [], "value": 90.0},
  {"comment": "", "display_value": 10.8, "error": null, "expression": "10.8", "favorite": false, "feature": "Hole11", "input": "Diameter", "name": "d50", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 10.8},
  {"comment": "", "display_value": 0.2, "error": null, "expression": "0.2", "favorite": false, "feature": "Hole11", "input": "Depth", "name": "d51", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 0.2},
  {"comment": "", "display_value": 5.8, "error": null, "expression": "5.800000000000001", "favorite": false, "feature": "Hole12", "input": "Diameter", "name": "d52", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 5.8},
  {"comment": "", "display_value": 0.2, "error": null, "expression": "0.2", "favorite": false, "feature": "Hole12", "input": "Depth", "name": "d53", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 0.2},
  {"comment": "", "display_value": 10.4, "error": null, "expression": "10.4", "favorite": false, "feature": "Hole13", "input": "Diameter", "name": "d54", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 10.4},
  {"comment": "", "display_value": 1.0, "error": null, "expression": "1", "favorite": false, "feature": "Hole13", "input": "Depth", "name": "d55", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 1.0},
  {"comment": "", "display_value": 5.4, "error": null, "expression": "5.4", "favorite": false, "feature": "Hole14", "input": "Diameter", "name": "d56", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 5.4},
  {"comment": "", "display_value": 11.0, "error": null, "expression": "11", "favorite": false, "feature": "Hole14", "input": "Depth", "name": "d57", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 11.0},
  {"comment": "", "display_value": 10.4, "error": null, "expression": "10.4", "favorite": false, "feature": "Hole14", "input": "Countersink diameter", "name": "d58", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 10.4},
  {"comment": "", "display_value": 90.0, "error": null, "expression": "90", "favorite": false, "feature": "Hole14", "input": "Countersink angle", "name": "d59", "source": "feature", "unit": "deg", "used_by": [], "uses": [], "value": 90.0},
  {"comment": "", "display_value": 10.8, "error": null, "expression": "10.8", "favorite": false, "feature": "Hole15", "input": "Diameter", "name": "d60", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 10.8},
  {"comment": "", "display_value": 0.2, "error": null, "expression": "0.2", "favorite": false, "feature": "Hole15", "input": "Depth", "name": "d61", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 0.2},
  {"comment": "", "display_value": 5.8, "error": null, "expression": "5.800000000000001", "favorite": false, "feature": "Hole16", "input": "Diameter", "name": "d62", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 5.8},
  {"comment": "", "display_value": 0.2, "error": null, "expression": "0.2", "favorite": false, "feature": "Hole16", "input": "Depth", "name": "d63", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 0.2},
  {"comment": "", "display_value": 12.0, "error": null, "expression": "glazing_wood_depth", "favorite": false, "feature": "Extrude7", "input": "Distance", "name": "d64", "source": "feature", "unit": "mm", "used_by": [], "uses": ["glazing_wood_depth"], "value": 12.0},
  {"comment": "", "display_value": 12.0, "error": null, "expression": "glazing_wood_depth", "favorite": false, "feature": "Extrude8", "input": "Distance", "name": "d65", "source": "feature", "unit": "mm", "used_by": [], "uses": ["glazing_wood_depth"], "value": 12.0},
  {"comment": "", "display_value": 840.0, "error": null, "expression": "840", "favorite": false, "feature": "Box5", "input": "Length", "name": "d66", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 840.0},
  {"comment": "", "display_value": 4.0, "error": null, "expression": "4", "favorite": false, "feature": "Box5", "input": "Width", "name": "d67", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 4.0},
  {"comment": "", "display_value": 360.0, "error": null, "expression": "360", "favorite": false, "feature": "Box5", "input": "Height", "name": "d68", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 360.0}
]
~~~


Reported parameter cycles:

~~~json
[
]
~~~

## Ordered native feature history

Component, sketch, target and selector references retain their native meaning.
An absent detail or an omitted field is unknown. Suppressed/rolled-back entries must not be blindly executed.
A body name or geometric selector is not a proven persistent topology identity.

### Step 1 — feature 11

Native summary:

~~~json
{
  "id": 11,
  "name": "d1_Hub75PanelBasic__Profile",
  "type": "Sketch"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 9,
    "plane": {
      "name": "XZ",
      "type": "origin"
    }
  },
  "error": null,
  "id": 11,
  "inputs": [],
  "name": "d1_Hub75PanelBasic__Profile",
  "omitted": [
    {
      "field": "sketch",
      "what": "the sketch geometry (sketch.inspect; edit it with the sketch commands)"
    }
  ],
  "rolled_back": false,
  "suppressed": false,
  "type": "sketch",
  "type_name": "Sketch",
  "warning": null
}
~~~

### Step 2 — feature 12

Native summary:

~~~json
{
  "id": 12,
  "name": "Extrude1",
  "type": "ExtrudeFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body_names": [
      "Hub75PanelBasic"
    ],
    "component": 9,
    "extent": {
      "convention": "total_distance",
      "direction": "symmetric",
      "distance": "14.5"
    },
    "operation": "new_body",
    "profiles": {
      "type": "all"
    },
    "sketch": 11
  },
  "error": null,
  "id": 12,
  "inputs": [
    {
      "expression": "14.5",
      "label": "Distance",
      "param": "d1",
      "unit": "mm"
    }
  ],
  "name": "Extrude1",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "extrude",
  "type_name": "ExtrudeFeature",
  "warning": null
}
~~~

### Step 3 — feature 19

Native summary:

~~~json
{
  "id": 19,
  "name": "Box1",
  "type": "BoxFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body_names": [
      "Board"
    ],
    "component": 17,
    "corner": [
      "-(frame_wood_thickness / 2)",
      0.0,
      0.0
    ],
    "height": "opening_height",
    "length": "frame_wood_thickness",
    "operation": "new_body",
    "width": "cabinet_depth"
  },
  "error": null,
  "id": 19,
  "inputs": [
    {
      "expression": "frame_wood_thickness",
      "label": "Length",
      "param": "d2",
      "unit": "mm"
    },
    {
      "expression": "cabinet_depth",
      "label": "Width",
      "param": "d3",
      "unit": "mm"
    },
    {
      "expression": "opening_height",
      "label": "Height",
      "param": "d4",
      "unit": "mm"
    }
  ],
  "name": "Box1",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "box",
  "type_name": "BoxFeature",
  "warning": null
}
~~~

### Step 4 — feature 23

Native summary:

~~~json
{
  "id": 23,
  "name": "Box2",
  "type": "BoxFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body_names": [
      "Board_2"
    ],
    "component": 21,
    "corner": [
      "-((opening_width + (frame_wood_thickness * 2)) / 2)",
      0.0,
      0.0
    ],
    "height": "frame_wood_thickness",
    "length": "opening_width + (frame_wood_thickness * 2)",
    "operation": "new_body",
    "width": "cabinet_depth"
  },
  "error": null,
  "id": 23,
  "inputs": [
    {
      "expression": "opening_width + (frame_wood_thickness * 2)",
      "label": "Length",
      "param": "d5",
      "unit": "mm"
    },
    {
      "expression": "cabinet_depth",
      "label": "Width",
      "param": "d6",
      "unit": "mm"
    },
    {
      "expression": "frame_wood_thickness",
      "label": "Height",
      "param": "d7",
      "unit": "mm"
    }
  ],
  "name": "Box2",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "box",
  "type_name": "BoxFeature",
  "warning": null
}
~~~

### Step 5 — feature 24

Native summary:

~~~json
{
  "id": 24,
  "name": "Fillet1",
  "type": "FilletFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body": "Board_2",
    "component": 21,
    "edges": [
      [
        -434.0,
        50.0,
        0.0
      ],
      [
        434.0,
        50.0,
        0.0
      ]
    ],
    "radius": "corner_radius",
    "turn": "auto"
  },
  "error": null,
  "id": 24,
  "inputs": [
    {
      "expression": "corner_radius",
      "label": "Radius",
      "param": "d8",
      "unit": "mm"
    }
  ],
  "name": "Fillet1",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "fillet",
  "type_name": "FilletFeature",
  "warning": null
}
~~~

### Step 6 — feature 27

Native summary:

~~~json
{
  "id": 27,
  "name": "Box3",
  "type": "BoxFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body_names": [
      "Board_3"
    ],
    "component": 25,
    "corner": [
      "-((opening_width + (frame_wood_thickness * 2)) / 2)",
      0.0,
      0.0
    ],
    "height": "frame_wood_thickness",
    "length": "opening_width + (frame_wood_thickness * 2)",
    "operation": "new_body",
    "width": "((cabinet_depth + (panel_wood_thickness)) + (roof_rear_overhang)) - (-(roof_front_overhang))"
  },
  "error": null,
  "id": 27,
  "inputs": [
    {
      "expression": "opening_width + (frame_wood_thickness * 2)",
      "label": "Length",
      "param": "d9",
      "unit": "mm"
    },
    {
      "expression": "((cabinet_depth + (panel_wood_thickness)) + (roof_rear_overhang)) - (-(roof_front_overhang))",
      "label": "Width",
      "param": "d10",
      "unit": "mm"
    },
    {
      "expression": "frame_wood_thickness",
      "label": "Height",
      "param": "d11",
      "unit": "mm"
    }
  ],
  "name": "Box3",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "box",
  "type_name": "BoxFeature",
  "warning": null
}
~~~

### Step 7 — feature 28

Native summary:

~~~json
{
  "id": 28,
  "name": "Fillet2",
  "type": "FilletFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body": "Board_3",
    "component": 25,
    "edges": [
      [
        -434.0,
        60.0,
        12.0
      ],
      [
        434.0,
        60.0,
        12.0
      ]
    ],
    "radius": "corner_radius",
    "turn": "auto"
  },
  "error": null,
  "id": 28,
  "inputs": [
    {
      "expression": "corner_radius",
      "label": "Radius",
      "param": "d12",
      "unit": "mm"
    }
  ],
  "name": "Fillet2",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "fillet",
  "type_name": "FilletFeature",
  "warning": null
}
~~~

### Step 8 — feature 31

Native summary:

~~~json
{
  "id": 31,
  "name": "Box4",
  "type": "BoxFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body_names": [
      "Board_4"
    ],
    "component": 29,
    "corner": [
      "-((opening_width + (frame_wood_thickness * 2)) / 2)",
      0.0,
      0.0
    ],
    "height": "frame_wood_thickness + (opening_height)",
    "length": "opening_width + (frame_wood_thickness * 2)",
    "operation": "new_body",
    "width": "panel_wood_thickness"
  },
  "error": null,
  "id": 31,
  "inputs": [
    {
      "expression": "opening_width + (frame_wood_thickness * 2)",
      "label": "Length",
      "param": "d13",
      "unit": "mm"
    },
    {
      "expression": "panel_wood_thickness",
      "label": "Width",
      "param": "d14",
      "unit": "mm"
    },
    {
      "expression": "frame_wood_thickness + (opening_height)",
      "label": "Height",
      "param": "d15",
      "unit": "mm"
    }
  ],
  "name": "Box4",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "box",
  "type_name": "BoxFeature",
  "warning": null
}
~~~

### Step 9 — feature 34

Native summary:

~~~json
{
  "id": 34,
  "name": "d6_CornerBracket__Profile",
  "type": "Sketch"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "plane": {
      "name": "XZ",
      "type": "origin"
    }
  },
  "error": null,
  "id": 34,
  "inputs": [],
  "name": "d6_CornerBracket__Profile",
  "omitted": [
    {
      "field": "sketch",
      "what": "the sketch geometry (sketch.inspect; edit it with the sketch commands)"
    }
  ],
  "rolled_back": false,
  "suppressed": false,
  "type": "sketch",
  "type_name": "Sketch",
  "warning": null
}
~~~

### Step 10 — feature 35

Native summary:

~~~json
{
  "id": 35,
  "name": "Extrude2",
  "type": "ExtrudeFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body_names": [
      "CornerBracket"
    ],
    "component": 32,
    "extent": {
      "convention": "total_distance",
      "direction": "symmetric",
      "distance": "bracket_width"
    },
    "operation": "new_body",
    "profiles": {
      "type": "all"
    },
    "sketch": 34
  },
  "error": null,
  "id": 35,
  "inputs": [
    {
      "expression": "bracket_width",
      "label": "Distance",
      "param": "d16",
      "unit": "mm"
    }
  ],
  "name": "Extrude2",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "extrude",
  "type_name": "ExtrudeFeature",
  "warning": null
}
~~~

### Step 11 — feature 36

Native summary:

~~~json
{
  "id": 36,
  "name": "Fillet3",
  "type": "FilletFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body": "CornerBracket",
    "component": 32,
    "edges": [
      [
        0.0,
        0.0,
        0.0
      ]
    ],
    "radius": "corner_radius",
    "turn": "auto"
  },
  "error": null,
  "id": 36,
  "inputs": [
    {
      "expression": "corner_radius",
      "label": "Radius",
      "param": "d17",
      "unit": "mm"
    }
  ],
  "name": "Fillet3",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "fillet",
  "type_name": "FilletFeature",
  "warning": null
}
~~~

### Step 12 — feature 37

Native summary:

~~~json
{
  "id": 37,
  "name": "Chamfer1",
  "type": "ChamferFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body": "CornerBracket",
    "component": 32,
    "distance": "2",
    "edges": [
      [
        60.0,
        -12.0,
        4.8
      ],
      [
        58.5,
        -12.0,
        10.5
      ],
      [
        25.5,
        -12.0,
        12.0
      ],
      [
        -9.0,
        -12.0,
        9.0
      ],
      [
        -12.0,
        -12.0,
        -25.5
      ],
      [
        -10.5,
        -12.0,
        -58.5
      ],
      [
        -4.8,
        -12.0,
        -60.0
      ],
      [
        60.0,
        12.0,
        4.8
      ],
      [
        58.5,
        12.0,
        10.5
      ],
      [
        25.5,
        12.0,
        12.0
      ],
      [
        -9.0,
        12.0,
        9.0
      ],
      [
        -12.0,
        12.0,
        -25.5
      ],
      [
        -10.5,
        12.0,
        -58.5
      ],
      [
        -4.8,
        12.0,
        -60.0
      ]
    ]
  },
  "error": null,
  "id": 37,
  "inputs": [
    {
      "expression": "2",
      "label": "Distance",
      "param": "d18",
      "unit": "mm"
    }
  ],
  "name": "Chamfer1",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "chamfer",
  "type_name": "ChamferFeature",
  "warning": null
}
~~~

### Step 13 — feature 38

Native summary:

~~~json
{
  "id": 38,
  "name": "Chamfer2",
  "type": "ChamferFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body": "CornerBracket",
    "component": 32,
    "distance": "0.6",
    "edges": [
      [
        29.7,
        -12.0,
        0.0
      ],
      [
        29.7,
        12.0,
        0.0
      ]
    ]
  },
  "error": null,
  "id": 38,
  "inputs": [
    {
      "expression": "0.6",
      "label": "Distance",
      "param": "d19",
      "unit": "mm"
    }
  ],
  "name": "Chamfer2",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "chamfer",
  "type_name": "ChamferFeature",
  "warning": null
}
~~~

### Step 14 — feature 39

Native summary:

~~~json
{
  "id": 39,
  "name": "d6_CornerBracket__Horizontal tip relief +Y",
  "type": "Sketch"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "plane": {
      "plane": {
        "origin": [
          57.292893218813454,
          12.707106781186548,
          0.0
        ],
        "x_dir": [
          0.7071067811865476,
          0.7071067811865475,
          0.0
        ],
        "y_dir": [
          -0.0,
          0.0,
          1.0
        ]
      },
      "type": "custom"
    }
  },
  "error": null,
  "id": 39,
  "inputs": [],
  "name": "d6_CornerBracket__Horizontal tip relief +Y",
  "omitted": [
    {
      "field": "sketch",
      "what": "the sketch geometry (sketch.inspect; edit it with the sketch commands)"
    }
  ],
  "rolled_back": false,
  "suppressed": false,
  "type": "sketch",
  "type_name": "Sketch",
  "warning": null
}
~~~

### Step 15 — feature 40

Native summary:

~~~json
{
  "id": 40,
  "name": "Extrude3",
  "type": "ExtrudeFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "extent": {
      "convention": "total_distance",
      "direction": "positive",
      "distance": "4.82842712474619"
    },
    "operation": "cut",
    "profiles": {
      "type": "all"
    },
    "sketch": 39,
    "targets": [
      "CornerBracket"
    ]
  },
  "error": null,
  "id": 40,
  "inputs": [
    {
      "expression": "4.82842712474619",
      "label": "Distance",
      "param": "d20",
      "unit": "mm"
    }
  ],
  "name": "Extrude3",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "extrude",
  "type_name": "ExtrudeFeature",
  "warning": null
}
~~~

### Step 16 — feature 41

Native summary:

~~~json
{
  "id": 41,
  "name": "d6_CornerBracket__Horizontal tip relief -Y",
  "type": "Sketch"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "plane": {
      "plane": {
        "origin": [
          57.292893218813454,
          -12.707106781186548,
          0.0
        ],
        "x_dir": [
          0.7071067811865476,
          -0.7071067811865475,
          0.0
        ],
        "y_dir": [
          0.0,
          0.0,
          1.0
        ]
      },
      "type": "custom"
    }
  },
  "error": null,
  "id": 41,
  "inputs": [],
  "name": "d6_CornerBracket__Horizontal tip relief -Y",
  "omitted": [
    {
      "field": "sketch",
      "what": "the sketch geometry (sketch.inspect; edit it with the sketch commands)"
    }
  ],
  "rolled_back": false,
  "suppressed": false,
  "type": "sketch",
  "type_name": "Sketch",
  "warning": null
}
~~~

### Step 17 — feature 42

Native summary:

~~~json
{
  "id": 42,
  "name": "Extrude4",
  "type": "ExtrudeFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "extent": {
      "convention": "total_distance",
      "direction": "negative",
      "distance": "4.82842712474619"
    },
    "operation": "cut",
    "profiles": {
      "type": "all"
    },
    "sketch": 41,
    "targets": [
      "CornerBracket"
    ]
  },
  "error": null,
  "id": 42,
  "inputs": [
    {
      "expression": "4.82842712474619",
      "label": "Distance",
      "param": "d21",
      "unit": "mm"
    }
  ],
  "name": "Extrude4",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "extrude",
  "type_name": "ExtrudeFeature",
  "warning": null
}
~~~

### Step 18 — feature 43

Native summary:

~~~json
{
  "id": 43,
  "name": "d6_CornerBracket__Vertical tip relief +Y",
  "type": "Sketch"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "plane": {
      "plane": {
        "origin": [
          0.0,
          9.292893218813452,
          -60.707106781186546
        ],
        "x_dir": [
          0.0,
          0.7071067811865476,
          -0.7071067811865475
        ],
        "y_dir": [
          -1.0,
          0.0,
          0.0
        ]
      },
      "type": "custom"
    }
  },
  "error": null,
  "id": 43,
  "inputs": [],
  "name": "d6_CornerBracket__Vertical tip relief +Y",
  "omitted": [
    {
      "field": "sketch",
      "what": "the sketch geometry (sketch.inspect; edit it with the sketch commands)"
    }
  ],
  "rolled_back": false,
  "suppressed": false,
  "type": "sketch",
  "type_name": "Sketch",
  "warning": null
}
~~~

### Step 19 — feature 44

Native summary:

~~~json
{
  "id": 44,
  "name": "Extrude5",
  "type": "ExtrudeFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "extent": {
      "convention": "total_distance",
      "direction": "positive",
      "distance": "4.82842712474619"
    },
    "operation": "cut",
    "profiles": {
      "type": "all"
    },
    "sketch": 43,
    "targets": [
      "CornerBracket"
    ]
  },
  "error": null,
  "id": 44,
  "inputs": [
    {
      "expression": "4.82842712474619",
      "label": "Distance",
      "param": "d22",
      "unit": "mm"
    }
  ],
  "name": "Extrude5",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "extrude",
  "type_name": "ExtrudeFeature",
  "warning": null
}
~~~

### Step 20 — feature 45

Native summary:

~~~json
{
  "id": 45,
  "name": "d6_CornerBracket__Vertical tip relief -Y",
  "type": "Sketch"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "plane": {
      "plane": {
        "origin": [
          0.0,
          -9.292893218813452,
          -60.707106781186546
        ],
        "x_dir": [
          0.0,
          -0.7071067811865476,
          -0.7071067811865475
        ],
        "y_dir": [
          -1.0,
          0.0,
          -0.0
        ]
      },
      "type": "custom"
    }
  },
  "error": null,
  "id": 45,
  "inputs": [],
  "name": "d6_CornerBracket__Vertical tip relief -Y",
  "omitted": [
    {
      "field": "sketch",
      "what": "the sketch geometry (sketch.inspect; edit it with the sketch commands)"
    }
  ],
  "rolled_back": false,
  "suppressed": false,
  "type": "sketch",
  "type_name": "Sketch",
  "warning": null
}
~~~

### Step 21 — feature 46

Native summary:

~~~json
{
  "id": 46,
  "name": "Extrude6",
  "type": "ExtrudeFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "extent": {
      "convention": "total_distance",
      "direction": "negative",
      "distance": "4.82842712474619"
    },
    "operation": "cut",
    "profiles": {
      "type": "all"
    },
    "sketch": 45,
    "targets": [
      "CornerBracket"
    ]
  },
  "error": null,
  "id": 46,
  "inputs": [
    {
      "expression": "4.82842712474619",
      "label": "Distance",
      "param": "d23",
      "unit": "mm"
    }
  ],
  "name": "Extrude6",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "extrude",
  "type_name": "ExtrudeFeature",
  "warning": null
}
~~~

### Step 22 — feature 47

Native summary:

~~~json
{
  "id": 47,
  "name": "Hole1",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "depth": "1",
    "diameter": "10.4",
    "direction": [
      0.0,
      0.0,
      -1.0
    ],
    "hole": {
      "type": "simple"
    },
    "participants": [
      "CornerBracket"
    ],
    "position": [
      24.0,
      0.0,
      12.0
    ]
  },
  "error": null,
  "id": 47,
  "inputs": [
    {
      "expression": "10.4",
      "label": "Diameter",
      "param": "d24",
      "unit": "mm"
    },
    {
      "expression": "1",
      "label": "Depth",
      "param": "d25",
      "unit": "mm"
    }
  ],
  "name": "Hole1",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "hole",
  "type_name": "HoleFeature",
  "warning": null
}
~~~

### Step 23 — feature 48

Native summary:

~~~json
{
  "id": 48,
  "name": "Hole2",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "depth": "11",
    "diameter": "5.4",
    "direction": [
      0.0,
      0.0,
      -1.0
    ],
    "hole": {
      "cs_angle": "90",
      "cs_diameter": "10.4",
      "type": "countersink"
    },
    "participants": [
      "CornerBracket"
    ],
    "position": [
      24.0,
      0.0,
      11.0
    ]
  },
  "error": null,
  "id": 48,
  "inputs": [
    {
      "expression": "5.4",
      "label": "Diameter",
      "param": "d26",
      "unit": "mm"
    },
    {
      "expression": "11",
      "label": "Depth",
      "param": "d27",
      "unit": "mm"
    },
    {
      "expression": "10.4",
      "label": "Countersink diameter",
      "param": "d28",
      "unit": "mm"
    },
    {
      "expression": "90",
      "label": "Countersink angle",
      "param": "d29",
      "unit": "deg"
    }
  ],
  "name": "Hole2",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "hole",
  "type_name": "HoleFeature",
  "warning": null
}
~~~

### Step 24 — feature 49

Native summary:

~~~json
{
  "id": 49,
  "name": "Hole3",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "depth": "0.2",
    "diameter": "10.8",
    "direction": [
      0.0,
      0.0,
      -1.0
    ],
    "hole": {
      "type": "simple"
    },
    "participants": [
      "CornerBracket"
    ],
    "position": [
      24.0,
      0.0,
      12.0
    ]
  },
  "error": null,
  "id": 49,
  "inputs": [
    {
      "expression": "10.8",
      "label": "Diameter",
      "param": "d30",
      "unit": "mm"
    },
    {
      "expression": "0.2",
      "label": "Depth",
      "param": "d31",
      "unit": "mm"
    }
  ],
  "name": "Hole3",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "hole",
  "type_name": "HoleFeature",
  "warning": null
}
~~~

### Step 25 — feature 50

Native summary:

~~~json
{
  "id": 50,
  "name": "Hole4",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "depth": "0.2",
    "diameter": "5.800000000000001",
    "direction": [
      0.0,
      0.0,
      1.0
    ],
    "hole": {
      "type": "simple"
    },
    "participants": [
      "CornerBracket"
    ],
    "position": [
      24.0,
      0.0,
      0.0
    ]
  },
  "error": null,
  "id": 50,
  "inputs": [
    {
      "expression": "5.800000000000001",
      "label": "Diameter",
      "param": "d32",
      "unit": "mm"
    },
    {
      "expression": "0.2",
      "label": "Depth",
      "param": "d33",
      "unit": "mm"
    }
  ],
  "name": "Hole4",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "hole",
  "type_name": "HoleFeature",
  "warning": null
}
~~~

### Step 26 — feature 51

Native summary:

~~~json
{
  "id": 51,
  "name": "Hole5",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "depth": "1",
    "diameter": "10.4",
    "direction": [
      0.0,
      0.0,
      -1.0
    ],
    "hole": {
      "type": "simple"
    },
    "participants": [
      "CornerBracket"
    ],
    "position": [
      42.0,
      0.0,
      12.0
    ]
  },
  "error": null,
  "id": 51,
  "inputs": [
    {
      "expression": "10.4",
      "label": "Diameter",
      "param": "d34",
      "unit": "mm"
    },
    {
      "expression": "1",
      "label": "Depth",
      "param": "d35",
      "unit": "mm"
    }
  ],
  "name": "Hole5",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "hole",
  "type_name": "HoleFeature",
  "warning": null
}
~~~

### Step 27 — feature 52

Native summary:

~~~json
{
  "id": 52,
  "name": "Hole6",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "depth": "11",
    "diameter": "5.4",
    "direction": [
      0.0,
      0.0,
      -1.0
    ],
    "hole": {
      "cs_angle": "90",
      "cs_diameter": "10.4",
      "type": "countersink"
    },
    "participants": [
      "CornerBracket"
    ],
    "position": [
      42.0,
      0.0,
      11.0
    ]
  },
  "error": null,
  "id": 52,
  "inputs": [
    {
      "expression": "5.4",
      "label": "Diameter",
      "param": "d36",
      "unit": "mm"
    },
    {
      "expression": "11",
      "label": "Depth",
      "param": "d37",
      "unit": "mm"
    },
    {
      "expression": "10.4",
      "label": "Countersink diameter",
      "param": "d38",
      "unit": "mm"
    },
    {
      "expression": "90",
      "label": "Countersink angle",
      "param": "d39",
      "unit": "deg"
    }
  ],
  "name": "Hole6",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "hole",
  "type_name": "HoleFeature",
  "warning": null
}
~~~

### Step 28 — feature 53

Native summary:

~~~json
{
  "id": 53,
  "name": "Hole7",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "depth": "0.2",
    "diameter": "10.8",
    "direction": [
      0.0,
      0.0,
      -1.0
    ],
    "hole": {
      "type": "simple"
    },
    "participants": [
      "CornerBracket"
    ],
    "position": [
      42.0,
      0.0,
      12.0
    ]
  },
  "error": null,
  "id": 53,
  "inputs": [
    {
      "expression": "10.8",
      "label": "Diameter",
      "param": "d40",
      "unit": "mm"
    },
    {
      "expression": "0.2",
      "label": "Depth",
      "param": "d41",
      "unit": "mm"
    }
  ],
  "name": "Hole7",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "hole",
  "type_name": "HoleFeature",
  "warning": null
}
~~~

### Step 29 — feature 54

Native summary:

~~~json
{
  "id": 54,
  "name": "Hole8",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "depth": "0.2",
    "diameter": "5.800000000000001",
    "direction": [
      0.0,
      0.0,
      1.0
    ],
    "hole": {
      "type": "simple"
    },
    "participants": [
      "CornerBracket"
    ],
    "position": [
      42.0,
      0.0,
      0.0
    ]
  },
  "error": null,
  "id": 54,
  "inputs": [
    {
      "expression": "5.800000000000001",
      "label": "Diameter",
      "param": "d42",
      "unit": "mm"
    },
    {
      "expression": "0.2",
      "label": "Depth",
      "param": "d43",
      "unit": "mm"
    }
  ],
  "name": "Hole8",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "hole",
  "type_name": "HoleFeature",
  "warning": null
}
~~~

### Step 30 — feature 55

Native summary:

~~~json
{
  "id": 55,
  "name": "Hole9",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "depth": "1",
    "diameter": "10.4",
    "direction": [
      1.0,
      0.0,
      0.0
    ],
    "hole": {
      "type": "simple"
    },
    "participants": [
      "CornerBracket"
    ],
    "position": [
      -12.0,
      0.0,
      -24.0
    ]
  },
  "error": null,
  "id": 55,
  "inputs": [
    {
      "expression": "10.4",
      "label": "Diameter",
      "param": "d44",
      "unit": "mm"
    },
    {
      "expression": "1",
      "label": "Depth",
      "param": "d45",
      "unit": "mm"
    }
  ],
  "name": "Hole9",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "hole",
  "type_name": "HoleFeature",
  "warning": null
}
~~~

### Step 31 — feature 56

Native summary:

~~~json
{
  "id": 56,
  "name": "Hole10",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "depth": "11",
    "diameter": "5.4",
    "direction": [
      1.0,
      0.0,
      0.0
    ],
    "hole": {
      "cs_angle": "90",
      "cs_diameter": "10.4",
      "type": "countersink"
    },
    "participants": [
      "CornerBracket"
    ],
    "position": [
      -11.0,
      0.0,
      -24.0
    ]
  },
  "error": null,
  "id": 56,
  "inputs": [
    {
      "expression": "5.4",
      "label": "Diameter",
      "param": "d46",
      "unit": "mm"
    },
    {
      "expression": "11",
      "label": "Depth",
      "param": "d47",
      "unit": "mm"
    },
    {
      "expression": "10.4",
      "label": "Countersink diameter",
      "param": "d48",
      "unit": "mm"
    },
    {
      "expression": "90",
      "label": "Countersink angle",
      "param": "d49",
      "unit": "deg"
    }
  ],
  "name": "Hole10",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "hole",
  "type_name": "HoleFeature",
  "warning": null
}
~~~

### Step 32 — feature 57

Native summary:

~~~json
{
  "id": 57,
  "name": "Hole11",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "depth": "0.2",
    "diameter": "10.8",
    "direction": [
      1.0,
      0.0,
      0.0
    ],
    "hole": {
      "type": "simple"
    },
    "participants": [
      "CornerBracket"
    ],
    "position": [
      -12.0,
      0.0,
      -24.0
    ]
  },
  "error": null,
  "id": 57,
  "inputs": [
    {
      "expression": "10.8",
      "label": "Diameter",
      "param": "d50",
      "unit": "mm"
    },
    {
      "expression": "0.2",
      "label": "Depth",
      "param": "d51",
      "unit": "mm"
    }
  ],
  "name": "Hole11",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "hole",
  "type_name": "HoleFeature",
  "warning": null
}
~~~

### Step 33 — feature 58

Native summary:

~~~json
{
  "id": 58,
  "name": "Hole12",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "depth": "0.2",
    "diameter": "5.800000000000001",
    "direction": [
      -1.0,
      0.0,
      0.0
    ],
    "hole": {
      "type": "simple"
    },
    "participants": [
      "CornerBracket"
    ],
    "position": [
      0.0,
      0.0,
      -24.0
    ]
  },
  "error": null,
  "id": 58,
  "inputs": [
    {
      "expression": "5.800000000000001",
      "label": "Diameter",
      "param": "d52",
      "unit": "mm"
    },
    {
      "expression": "0.2",
      "label": "Depth",
      "param": "d53",
      "unit": "mm"
    }
  ],
  "name": "Hole12",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "hole",
  "type_name": "HoleFeature",
  "warning": null
}
~~~

### Step 34 — feature 59

Native summary:

~~~json
{
  "id": 59,
  "name": "Hole13",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "depth": "1",
    "diameter": "10.4",
    "direction": [
      1.0,
      0.0,
      0.0
    ],
    "hole": {
      "type": "simple"
    },
    "participants": [
      "CornerBracket"
    ],
    "position": [
      -12.0,
      0.0,
      -42.0
    ]
  },
  "error": null,
  "id": 59,
  "inputs": [
    {
      "expression": "10.4",
      "label": "Diameter",
      "param": "d54",
      "unit": "mm"
    },
    {
      "expression": "1",
      "label": "Depth",
      "param": "d55",
      "unit": "mm"
    }
  ],
  "name": "Hole13",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "hole",
  "type_name": "HoleFeature",
  "warning": null
}
~~~

### Step 35 — feature 60

Native summary:

~~~json
{
  "id": 60,
  "name": "Hole14",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "depth": "11",
    "diameter": "5.4",
    "direction": [
      1.0,
      0.0,
      0.0
    ],
    "hole": {
      "cs_angle": "90",
      "cs_diameter": "10.4",
      "type": "countersink"
    },
    "participants": [
      "CornerBracket"
    ],
    "position": [
      -11.0,
      0.0,
      -42.0
    ]
  },
  "error": null,
  "id": 60,
  "inputs": [
    {
      "expression": "5.4",
      "label": "Diameter",
      "param": "d56",
      "unit": "mm"
    },
    {
      "expression": "11",
      "label": "Depth",
      "param": "d57",
      "unit": "mm"
    },
    {
      "expression": "10.4",
      "label": "Countersink diameter",
      "param": "d58",
      "unit": "mm"
    },
    {
      "expression": "90",
      "label": "Countersink angle",
      "param": "d59",
      "unit": "deg"
    }
  ],
  "name": "Hole14",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "hole",
  "type_name": "HoleFeature",
  "warning": null
}
~~~

### Step 36 — feature 61

Native summary:

~~~json
{
  "id": 61,
  "name": "Hole15",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "depth": "0.2",
    "diameter": "10.8",
    "direction": [
      1.0,
      0.0,
      0.0
    ],
    "hole": {
      "type": "simple"
    },
    "participants": [
      "CornerBracket"
    ],
    "position": [
      -12.0,
      0.0,
      -42.0
    ]
  },
  "error": null,
  "id": 61,
  "inputs": [
    {
      "expression": "10.8",
      "label": "Diameter",
      "param": "d60",
      "unit": "mm"
    },
    {
      "expression": "0.2",
      "label": "Depth",
      "param": "d61",
      "unit": "mm"
    }
  ],
  "name": "Hole15",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "hole",
  "type_name": "HoleFeature",
  "warning": null
}
~~~

### Step 37 — feature 62

Native summary:

~~~json
{
  "id": 62,
  "name": "Hole16",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 32,
    "depth": "0.2",
    "diameter": "5.800000000000001",
    "direction": [
      -1.0,
      0.0,
      0.0
    ],
    "hole": {
      "type": "simple"
    },
    "participants": [
      "CornerBracket"
    ],
    "position": [
      0.0,
      0.0,
      -42.0
    ]
  },
  "error": null,
  "id": 62,
  "inputs": [
    {
      "expression": "5.800000000000001",
      "label": "Diameter",
      "param": "d62",
      "unit": "mm"
    },
    {
      "expression": "0.2",
      "label": "Depth",
      "param": "d63",
      "unit": "mm"
    }
  ],
  "name": "Hole16",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "hole",
  "type_name": "HoleFeature",
  "warning": null
}
~~~

### Step 38 — feature 72

Native summary:

~~~json
{
  "id": 72,
  "name": "d7_GlassStrip__Profile",
  "type": "Sketch"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 70,
    "plane": {
      "name": "XZ",
      "type": "origin"
    }
  },
  "error": null,
  "id": 72,
  "inputs": [],
  "name": "d7_GlassStrip__Profile",
  "omitted": [
    {
      "field": "sketch",
      "what": "the sketch geometry (sketch.inspect; edit it with the sketch commands)"
    }
  ],
  "rolled_back": false,
  "suppressed": false,
  "type": "sketch",
  "type_name": "Sketch",
  "warning": null
}
~~~

### Step 39 — feature 73

Native summary:

~~~json
{
  "id": 73,
  "name": "Extrude7",
  "type": "ExtrudeFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body_names": [
      "GlassStrip"
    ],
    "component": 70,
    "extent": {
      "convention": "total_distance",
      "direction": "positive",
      "distance": "glazing_wood_depth"
    },
    "operation": "new_body",
    "profiles": {
      "type": "all"
    },
    "sketch": 72
  },
  "error": null,
  "id": 73,
  "inputs": [
    {
      "expression": "glazing_wood_depth",
      "label": "Distance",
      "param": "d64",
      "unit": "mm"
    }
  ],
  "name": "Extrude7",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "extrude",
  "type_name": "ExtrudeFeature",
  "warning": null
}
~~~

### Step 40 — feature 77

Native summary:

~~~json
{
  "id": 77,
  "name": "d8_GlassStrip_2__Profile",
  "type": "Sketch"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 75,
    "plane": {
      "name": "XZ",
      "type": "origin"
    }
  },
  "error": null,
  "id": 77,
  "inputs": [],
  "name": "d8_GlassStrip_2__Profile",
  "omitted": [
    {
      "field": "sketch",
      "what": "the sketch geometry (sketch.inspect; edit it with the sketch commands)"
    }
  ],
  "rolled_back": false,
  "suppressed": false,
  "type": "sketch",
  "type_name": "Sketch",
  "warning": null
}
~~~

### Step 41 — feature 78

Native summary:

~~~json
{
  "id": 78,
  "name": "Extrude8",
  "type": "ExtrudeFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body_names": [
      "GlassStrip_2"
    ],
    "component": 75,
    "extent": {
      "convention": "total_distance",
      "direction": "positive",
      "distance": "glazing_wood_depth"
    },
    "operation": "new_body",
    "profiles": {
      "type": "all"
    },
    "sketch": 77
  },
  "error": null,
  "id": 78,
  "inputs": [
    {
      "expression": "glazing_wood_depth",
      "label": "Distance",
      "param": "d65",
      "unit": "mm"
    }
  ],
  "name": "Extrude8",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "extrude",
  "type_name": "ExtrudeFeature",
  "warning": null
}
~~~

### Step 42 — feature 82

Native summary:

~~~json
{
  "id": 82,
  "name": "Box5",
  "type": "BoxFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body_names": [
      "Window"
    ],
    "component": 80,
    "corner": [
      -420.0,
      "glazing_wood_depth",
      "frame_wood_thickness + ((opening_height - 360 mm) / 2)"
    ],
    "height": "360",
    "length": "840",
    "operation": "new_body",
    "width": "4"
  },
  "error": null,
  "id": 82,
  "inputs": [
    {
      "expression": "840",
      "label": "Length",
      "param": "d66",
      "unit": "mm"
    },
    {
      "expression": "4",
      "label": "Width",
      "param": "d67",
      "unit": "mm"
    },
    {
      "expression": "360",
      "label": "Height",
      "param": "d68",
      "unit": "mm"
    }
  ],
  "name": "Box5",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "box",
  "type_name": "BoxFeature",
  "warning": null
}
~~~

## Sketch reconstruction

Curve/point coordinates in the sketch plane are local 2D coordinates, not world XYZ.
Use origin + u*x_dir + v*y_dir with the corresponding plane frame.
Captured world points and world_plane are separate from component-local placement.
Keep curve IDs, endpoints, constraints, profiles and linked geometry together.

### Sketch 11

Native sketch summary:

~~~json
{
  "constraints": 0,
  "curves": 4,
  "dof": 8,
  "id": 11,
  "name": "d1_Hub75PanelBasic__Profile",
  "plane": {
    "origin": [
      0.0,
      0.0,
      0.0
    ],
    "x_dir": [
      1.0,
      0.0,
      0.0
    ],
    "y_dir": [
      0.0,
      0.0,
      -1.0
    ]
  },
  "points": 5,
  "profiles": 1,
  "status": "solved",
  "visible": false,
  "wires_ok": true
}
~~~


Frames, solver state and other native metadata:

~~~json
{
  "dof": 8,
  "failing": [],
  "fully_constrained": false,
  "id": 11,
  "name": "d1_Hub75PanelBasic__Profile",
  "planar_dof": 8,
  "plane": {
    "origin": [
      0.0,
      0.0,
      0.0
    ],
    "x_dir": [
      1.0,
      0.0,
      0.0
    ],
    "y_dir": [
      0.0,
      0.0,
      -1.0
    ]
  },
  "status": "solved",
  "visible": false,
  "wires_solve": null,
  "world_plane": {
    "origin": [
      0.0,
      32.25,
      33.14500000000001
    ],
    "x_dir": [
      1.0,
      0.0,
      0.0
    ],
    "y_dir": [
      0.0,
      0.0,
      -1.0
    ]
  }
}
~~~


Points:

~~~json
[
  {"at": [0.0, 0.0], "fixed": true, "fully_constrained": true, "id": "origin", "link": null, "world": [0.0, 32.25, 33.14500000000001]},
  {"at": [-79.85, 0.0], "fixed": false, "fully_constrained": false, "id": "a.start", "link": null, "world": [-79.85, 32.25, 33.14500000000001]},
  {"at": [79.85, 0.0], "fixed": false, "fully_constrained": false, "id": "a.end", "link": null, "world": [79.85, 32.25, 33.14500000000001]},
  {"at": [79.85, -319.71], "fixed": false, "fully_constrained": false, "id": "b.end", "link": null, "world": [79.85, 32.25, 352.855]},
  {"at": [-79.85, -319.71], "fixed": false, "fully_constrained": false, "id": "c.end", "link": null, "world": [-79.85, 32.25, 352.855]}
]
~~~


Curves:

~~~json
[
  {"construction": false, "end": "a.end", "end_at": [79.85, 0.0], "fixed": false, "fully_constrained": false, "id": "a", "start": "a.start", "start_at": [-79.85, 0.0], "type": "line"},
  {"construction": false, "end": "b.end", "end_at": [79.85, -319.71], "fixed": false, "fully_constrained": false, "id": "b", "start": "a.end", "start_at": [79.85, 0.0], "type": "line"},
  {"construction": false, "end": "c.end", "end_at": [-79.85, -319.71], "fixed": false, "fully_constrained": false, "id": "c", "start": "b.end", "start_at": [79.85, -319.71], "type": "line"},
  {"construction": false, "end": "a.start", "end_at": [-79.85, 0.0], "fixed": false, "fully_constrained": false, "id": "d", "start": "c.end", "start_at": [-79.85, -319.71], "type": "line"}
]
~~~


Constraints:

~~~json
[
]
~~~


Profiles:

~~~json
[
  {"area_mm2": 51057.68699999999, "centroid_sketch": [0.0, -159.855], "curves": ["a", "d", "c", "b"], "holes": [], "index": 0}
]
~~~


Profiles 3d:

~~~json
[
]
~~~


Links:

~~~json
[
]
~~~


Wires:

~~~json
[
]
~~~


Wire constraints:

~~~json
[
]
~~~

### Sketch 34

Native sketch summary:

~~~json
{
  "constraints": 1,
  "curves": 11,
  "dof": 20,
  "id": 34,
  "name": "d6_CornerBracket__Profile",
  "plane": {
    "origin": [
      0.0,
      0.0,
      0.0
    ],
    "x_dir": [
      1.0,
      0.0,
      0.0
    ],
    "y_dir": [
      0.0,
      0.0,
      -1.0
    ]
  },
  "points": 12,
  "profiles": 1,
  "status": "solved",
  "visible": false,
  "wires_ok": true
}
~~~


Frames, solver state and other native metadata:

~~~json
{
  "dof": 20,
  "failing": [],
  "fully_constrained": false,
  "id": 34,
  "name": "d6_CornerBracket__Profile",
  "planar_dof": 20,
  "plane": {
    "origin": [
      0.0,
      0.0,
      0.0
    ],
    "x_dir": [
      1.0,
      0.0,
      0.0
    ],
    "y_dir": [
      0.0,
      0.0,
      -1.0
    ]
  },
  "status": "solved",
  "visible": false,
  "wires_solve": null,
  "world_plane": {
    "origin": [
      -434.0,
      12.0,
      386.0
    ],
    "x_dir": [
      1.0,
      0.0,
      0.0
    ],
    "y_dir": [
      0.0,
      0.0,
      -1.0
    ]
  }
}
~~~


Points:

~~~json
[
  {"at": [0.0, 0.0], "fixed": true, "fully_constrained": true, "id": "origin", "link": null, "world": [-434.0, 12.0, 386.0]},
  {"at": [0.0, 0.0], "fixed": false, "fully_constrained": true, "id": "i_corner.start", "link": null, "world": [-434.0, 12.0, 386.0]},
  {"at": [59.4, 0.0], "fixed": false, "fully_constrained": false, "id": "i_corner.end", "link": null, "world": [-374.6, 12.0, 386.0]},
  {"at": [60.0, -0.6], "fixed": false, "fully_constrained": false, "id": "tip_hor_relief.end", "link": null, "world": [-374.0, 12.0, 386.6]},
  {"at": [60.0, -9.0], "fixed": false, "fully_constrained": false, "id": "o_hor_tip.end", "link": null, "world": [-374.0, 12.0, 395.0]},
  {"at": [57.0, -12.0], "fixed": false, "fully_constrained": false, "id": "o_hor_bevel.end", "link": null, "world": [-377.0, 12.0, 398.0]},
  {"at": [-6.0, -12.0], "fixed": false, "fully_constrained": false, "id": "o_hor.end", "link": null, "world": [-440.0, 12.0, 398.0]},
  {"at": [-12.0, -6.0], "fixed": false, "fully_constrained": false, "id": "o_corner.end", "link": null, "world": [-446.0, 12.0, 392.0]},
  {"at": [-12.0, 57.0], "fixed": false, "fully_constrained": false, "id": "o_vert.end", "link": null, "world": [-446.0, 12.0, 329.0]},
  {"at": [-9.0, 60.0], "fixed": false, "fully_constrained": false, "id": "o_vert_bevel.end", "link": null, "world": [-443.0, 12.0, 326.0]},
  {"at": [-0.6, 60.0], "fixed": false, "fully_constrained": false, "id": "o_vert_end.end", "link": null, "world": [-434.6, 12.0, 326.0]},
  {"at": [0.0, 59.4], "fixed": false, "fully_constrained": false, "id": "tip_vert_relief.end", "link": null, "world": [-434.0, 12.0, 326.6]}
]
~~~


Curves:

~~~json
[
  {"construction": false, "end": "i_corner.end", "end_at": [59.4, 0.0], "fixed": false, "fully_constrained": false, "id": "i_corner", "start": "i_corner.start", "start_at": [0.0, 0.0], "type": "line"},
  {"construction": false, "end": "tip_hor_relief.end", "end_at": [60.0, -0.6], "fixed": false, "fully_constrained": false, "id": "tip_hor_relief", "start": "i_corner.end", "start_at": [59.4, 0.0], "type": "line"},
  {"construction": false, "end": "o_hor_tip.end", "end_at": [60.0, -9.0], "fixed": false, "fully_constrained": false, "id": "o_hor_tip", "start": "tip_hor_relief.end", "start_at": [60.0, -0.6], "type": "line"},
  {"construction": false, "end": "o_hor_bevel.end", "end_at": [57.0, -12.0], "fixed": false, "fully_constrained": false, "id": "o_hor_bevel", "start": "o_hor_tip.end", "start_at": [60.0, -9.0], "type": "line"},
  {"construction": false, "end": "o_hor.end", "end_at": [-6.0, -12.0], "fixed": false, "fully_constrained": false, "id": "o_hor", "start": "o_hor_bevel.end", "start_at": [57.0, -12.0], "type": "line"},
  {"construction": false, "end": "o_corner.end", "end_at": [-12.0, -6.0], "fixed": false, "fully_constrained": false, "id": "o_corner", "start": "o_hor.end", "start_at": [-6.0, -12.0], "type": "line"},
  {"construction": false, "end": "o_vert.end", "end_at": [-12.0, 57.0], "fixed": false, "fully_constrained": false, "id": "o_vert", "start": "o_corner.end", "start_at": [-12.0, -6.0], "type": "line"},
  {"construction": false, "end": "o_vert_bevel.end", "end_at": [-9.0, 60.0], "fixed": false, "fully_constrained": false, "id": "o_vert_bevel", "start": "o_vert.end", "start_at": [-12.0, 57.0], "type": "line"},
  {"construction": false, "end": "o_vert_end.end", "end_at": [-0.6, 60.0], "fixed": false, "fully_constrained": false, "id": "o_vert_end", "start": "o_vert_bevel.end", "start_at": [-9.0, 60.0], "type": "line"},
  {"construction": false, "end": "tip_vert_relief.end", "end_at": [0.0, 59.4], "fixed": false, "fully_constrained": false, "id": "tip_vert_relief", "start": "o_vert_end.end", "start_at": [-0.6, 60.0], "type": "line"},
  {"construction": false, "end": "i_corner.start", "end_at": [0.0, 0.0], "fixed": false, "fully_constrained": false, "id": "v_tip", "start": "tip_vert_relief.end", "start_at": [0.0, 59.4], "type": "line"}
]
~~~


Constraints:

~~~json
[
  {"id": "k1", "name": "Coincident", "p": 0, "q": 1, "type": "coincident"}
]
~~~


Profiles:

~~~json
[
  {"area_mm2": 1556.6399999999999, "centroid_sketch": [10.515772432932469, 10.515772432932469], "curves": ["i_corner", "v_tip", "tip_vert_relief", "o_vert_end", "o_vert_bevel", "o_vert", "o_corner", "o_hor", "o_hor_bevel", "o_hor_tip", "tip_hor_relief"], "holes": [], "index": 0}
]
~~~


Profiles 3d:

~~~json
[
]
~~~


Links:

~~~json
[
]
~~~


Wires:

~~~json
[
]
~~~


Wire constraints:

~~~json
[
]
~~~

### Sketch 39

Native sketch summary:

~~~json
{
  "constraints": 0,
  "curves": 3,
  "dof": 6,
  "id": 39,
  "name": "d6_CornerBracket__Horizontal tip relief +Y",
  "plane": {
    "origin": [
      57.292893218813454,
      12.707106781186548,
      0.0
    ],
    "x_dir": [
      0.7071067811865476,
      0.7071067811865475,
      0.0
    ],
    "y_dir": [
      -0.0,
      0.0,
      1.0
    ]
  },
  "points": 4,
  "profiles": 1,
  "status": "solved",
  "visible": false,
  "wires_ok": true
}
~~~


Frames, solver state and other native metadata:

~~~json
{
  "dof": 6,
  "failing": [],
  "fully_constrained": false,
  "id": 39,
  "name": "d6_CornerBracket__Horizontal tip relief +Y",
  "planar_dof": 6,
  "plane": {
    "origin": [
      57.292893218813454,
      12.707106781186548,
      0.0
    ],
    "x_dir": [
      0.7071067811865476,
      0.7071067811865475,
      0.0
    ],
    "y_dir": [
      -0.0,
      0.0,
      1.0
    ]
  },
  "status": "solved",
  "visible": false,
  "wires_solve": null,
  "world_plane": {
    "origin": [
      -376.70710678118655,
      24.707106781186546,
      386.0
    ],
    "x_dir": [
      0.7071067811865476,
      0.7071067811865475,
      0.0
    ],
    "y_dir": [
      -0.0,
      0.0,
      1.0
    ]
  }
}
~~~


Points:

~~~json
[
  {"at": [0.0, 0.0], "fixed": true, "fully_constrained": true, "id": "origin", "link": null, "world": [-376.70710678118655, 24.707106781186546, 386.0]},
  {"at": [-1.6, -1.0], "fixed": false, "fully_constrained": false, "id": "a.start", "link": null, "world": [-377.838477631085, 23.57573593128807, 385.0]},
  {"at": [1.0, -1.0], "fixed": false, "fully_constrained": false, "id": "a.end", "link": null, "world": [-376.0, 25.414213562373092, 385.0]},
  {"at": [1.0, 1.6], "fixed": false, "fully_constrained": false, "id": "b.end", "link": null, "world": [-376.0, 25.414213562373092, 387.6]}
]
~~~


Curves:

~~~json
[
  {"construction": false, "end": "a.end", "end_at": [1.0, -1.0], "fixed": false, "fully_constrained": false, "id": "a", "start": "a.start", "start_at": [-1.6, -1.0], "type": "line"},
  {"construction": false, "end": "b.end", "end_at": [1.0, 1.6], "fixed": false, "fully_constrained": false, "id": "b", "start": "a.end", "start_at": [1.0, -1.0], "type": "line"},
  {"construction": false, "end": "a.start", "end_at": [-1.6, -1.0], "fixed": false, "fully_constrained": false, "id": "c", "start": "b.end", "start_at": [1.0, 1.6], "type": "line"}
]
~~~


Constraints:

~~~json
[
]
~~~


Profiles:

~~~json
[
  {"area_mm2": 3.3800000000000003, "centroid_sketch": [0.1333333333333333, -0.1333333333333333], "curves": ["a", "b", "c"], "holes": [], "index": 0}
]
~~~


Profiles 3d:

~~~json
[
]
~~~


Links:

~~~json
[
]
~~~


Wires:

~~~json
[
]
~~~


Wire constraints:

~~~json
[
]
~~~

### Sketch 41

Native sketch summary:

~~~json
{
  "constraints": 0,
  "curves": 3,
  "dof": 6,
  "id": 41,
  "name": "d6_CornerBracket__Horizontal tip relief -Y",
  "plane": {
    "origin": [
      57.292893218813454,
      -12.707106781186548,
      0.0
    ],
    "x_dir": [
      0.7071067811865476,
      -0.7071067811865475,
      0.0
    ],
    "y_dir": [
      0.0,
      0.0,
      1.0
    ]
  },
  "points": 4,
  "profiles": 1,
  "status": "solved",
  "visible": false,
  "wires_ok": true
}
~~~


Frames, solver state and other native metadata:

~~~json
{
  "dof": 6,
  "failing": [],
  "fully_constrained": false,
  "id": 41,
  "name": "d6_CornerBracket__Horizontal tip relief -Y",
  "planar_dof": 6,
  "plane": {
    "origin": [
      57.292893218813454,
      -12.707106781186548,
      0.0
    ],
    "x_dir": [
      0.7071067811865476,
      -0.7071067811865475,
      0.0
    ],
    "y_dir": [
      0.0,
      0.0,
      1.0
    ]
  },
  "status": "solved",
  "visible": false,
  "wires_solve": null,
  "world_plane": {
    "origin": [
      -376.70710678118655,
      -0.7071067811865479,
      386.0
    ],
    "x_dir": [
      0.7071067811865476,
      -0.7071067811865475,
      0.0
    ],
    "y_dir": [
      0.0,
      0.0,
      1.0
    ]
  }
}
~~~


Points:

~~~json
[
  {"at": [0.0, 0.0], "fixed": true, "fully_constrained": true, "id": "origin", "link": null, "world": [-376.70710678118655, -0.7071067811865479, 386.0]},
  {"at": [-1.6, -1.0], "fixed": false, "fully_constrained": false, "id": "a.start", "link": null, "world": [-377.838477631085, 0.4242640687119281, 385.0]},
  {"at": [1.0, -1.0], "fixed": false, "fully_constrained": false, "id": "a.end", "link": null, "world": [-376.0, -1.4142135623730954, 385.0]},
  {"at": [1.0, 1.6], "fixed": false, "fully_constrained": false, "id": "b.end", "link": null, "world": [-376.0, -1.4142135623730954, 387.6]}
]
~~~


Curves:

~~~json
[
  {"construction": false, "end": "a.end", "end_at": [1.0, -1.0], "fixed": false, "fully_constrained": false, "id": "a", "start": "a.start", "start_at": [-1.6, -1.0], "type": "line"},
  {"construction": false, "end": "b.end", "end_at": [1.0, 1.6], "fixed": false, "fully_constrained": false, "id": "b", "start": "a.end", "start_at": [1.0, -1.0], "type": "line"},
  {"construction": false, "end": "a.start", "end_at": [-1.6, -1.0], "fixed": false, "fully_constrained": false, "id": "c", "start": "b.end", "start_at": [1.0, 1.6], "type": "line"}
]
~~~


Constraints:

~~~json
[
]
~~~


Profiles:

~~~json
[
  {"area_mm2": 3.3800000000000003, "centroid_sketch": [0.1333333333333333, -0.1333333333333333], "curves": ["a", "b", "c"], "holes": [], "index": 0}
]
~~~


Profiles 3d:

~~~json
[
]
~~~


Links:

~~~json
[
]
~~~


Wires:

~~~json
[
]
~~~


Wire constraints:

~~~json
[
]
~~~

### Sketch 43

Native sketch summary:

~~~json
{
  "constraints": 0,
  "curves": 3,
  "dof": 6,
  "id": 43,
  "name": "d6_CornerBracket__Vertical tip relief +Y",
  "plane": {
    "origin": [
      0.0,
      9.292893218813452,
      -60.707106781186546
    ],
    "x_dir": [
      0.0,
      0.7071067811865476,
      -0.7071067811865475
    ],
    "y_dir": [
      -1.0,
      0.0,
      0.0
    ]
  },
  "points": 4,
  "profiles": 1,
  "status": "solved",
  "visible": false,
  "wires_ok": true
}
~~~


Frames, solver state and other native metadata:

~~~json
{
  "dof": 6,
  "failing": [],
  "fully_constrained": false,
  "id": 43,
  "name": "d6_CornerBracket__Vertical tip relief +Y",
  "planar_dof": 6,
  "plane": {
    "origin": [
      0.0,
      9.292893218813452,
      -60.707106781186546
    ],
    "x_dir": [
      0.0,
      0.7071067811865476,
      -0.7071067811865475
    ],
    "y_dir": [
      -1.0,
      0.0,
      0.0
    ]
  },
  "status": "solved",
  "visible": false,
  "wires_solve": null,
  "world_plane": {
    "origin": [
      -434.0,
      21.292893218813454,
      325.29289321881345
    ],
    "x_dir": [
      0.0,
      0.7071067811865476,
      -0.7071067811865475
    ],
    "y_dir": [
      -1.0,
      0.0,
      0.0
    ]
  }
}
~~~


Points:

~~~json
[
  {"at": [0.0, 0.0], "fixed": true, "fully_constrained": true, "id": "origin", "link": null, "world": [-434.0, 21.292893218813454, 325.29289321881345]},
  {"at": [-1.6, -1.0], "fixed": false, "fully_constrained": false, "id": "a.start", "link": null, "world": [-433.0, 20.161522368914977, 326.4242640687119]},
  {"at": [1.0, -1.0], "fixed": false, "fully_constrained": false, "id": "a.end", "link": null, "world": [-433.0, 22.0, 324.5857864376269]},
  {"at": [1.0, 1.6], "fixed": false, "fully_constrained": false, "id": "b.end", "link": null, "world": [-435.6, 22.0, 324.5857864376269]}
]
~~~


Curves:

~~~json
[
  {"construction": false, "end": "a.end", "end_at": [1.0, -1.0], "fixed": false, "fully_constrained": false, "id": "a", "start": "a.start", "start_at": [-1.6, -1.0], "type": "line"},
  {"construction": false, "end": "b.end", "end_at": [1.0, 1.6], "fixed": false, "fully_constrained": false, "id": "b", "start": "a.end", "start_at": [1.0, -1.0], "type": "line"},
  {"construction": false, "end": "a.start", "end_at": [-1.6, -1.0], "fixed": false, "fully_constrained": false, "id": "c", "start": "b.end", "start_at": [1.0, 1.6], "type": "line"}
]
~~~


Constraints:

~~~json
[
]
~~~


Profiles:

~~~json
[
  {"area_mm2": 3.3800000000000003, "centroid_sketch": [0.1333333333333333, -0.1333333333333333], "curves": ["a", "b", "c"], "holes": [], "index": 0}
]
~~~


Profiles 3d:

~~~json
[
]
~~~


Links:

~~~json
[
]
~~~


Wires:

~~~json
[
]
~~~


Wire constraints:

~~~json
[
]
~~~

### Sketch 45

Native sketch summary:

~~~json
{
  "constraints": 0,
  "curves": 3,
  "dof": 6,
  "id": 45,
  "name": "d6_CornerBracket__Vertical tip relief -Y",
  "plane": {
    "origin": [
      0.0,
      -9.292893218813452,
      -60.707106781186546
    ],
    "x_dir": [
      0.0,
      -0.7071067811865476,
      -0.7071067811865475
    ],
    "y_dir": [
      -1.0,
      0.0,
      -0.0
    ]
  },
  "points": 4,
  "profiles": 1,
  "status": "solved",
  "visible": false,
  "wires_ok": true
}
~~~


Frames, solver state and other native metadata:

~~~json
{
  "dof": 6,
  "failing": [],
  "fully_constrained": false,
  "id": 45,
  "name": "d6_CornerBracket__Vertical tip relief -Y",
  "planar_dof": 6,
  "plane": {
    "origin": [
      0.0,
      -9.292893218813452,
      -60.707106781186546
    ],
    "x_dir": [
      0.0,
      -0.7071067811865476,
      -0.7071067811865475
    ],
    "y_dir": [
      -1.0,
      0.0,
      -0.0
    ]
  },
  "status": "solved",
  "visible": false,
  "wires_solve": null,
  "world_plane": {
    "origin": [
      -434.0,
      2.707106781186548,
      325.29289321881345
    ],
    "x_dir": [
      0.0,
      -0.7071067811865476,
      -0.7071067811865475
    ],
    "y_dir": [
      -1.0,
      0.0,
      -0.0
    ]
  }
}
~~~


Points:

~~~json
[
  {"at": [0.0, 0.0], "fixed": true, "fully_constrained": true, "id": "origin", "link": null, "world": [-434.0, 2.707106781186548, 325.29289321881345]},
  {"at": [-1.6, -1.0], "fixed": false, "fully_constrained": false, "id": "a.start", "link": null, "world": [-433.0, 3.8384776310850244, 326.4242640687119]},
  {"at": [1.0, -1.0], "fixed": false, "fully_constrained": false, "id": "a.end", "link": null, "world": [-433.0, 2.0000000000000004, 324.5857864376269]},
  {"at": [1.0, 1.6], "fixed": false, "fully_constrained": false, "id": "b.end", "link": null, "world": [-435.6, 2.0000000000000004, 324.5857864376269]}
]
~~~


Curves:

~~~json
[
  {"construction": false, "end": "a.end", "end_at": [1.0, -1.0], "fixed": false, "fully_constrained": false, "id": "a", "start": "a.start", "start_at": [-1.6, -1.0], "type": "line"},
  {"construction": false, "end": "b.end", "end_at": [1.0, 1.6], "fixed": false, "fully_constrained": false, "id": "b", "start": "a.end", "start_at": [1.0, -1.0], "type": "line"},
  {"construction": false, "end": "a.start", "end_at": [-1.6, -1.0], "fixed": false, "fully_constrained": false, "id": "c", "start": "b.end", "start_at": [1.0, 1.6], "type": "line"}
]
~~~


Constraints:

~~~json
[
]
~~~


Profiles:

~~~json
[
  {"area_mm2": 3.3800000000000003, "centroid_sketch": [0.1333333333333333, -0.1333333333333333], "curves": ["a", "b", "c"], "holes": [], "index": 0}
]
~~~


Profiles 3d:

~~~json
[
]
~~~


Links:

~~~json
[
]
~~~


Wires:

~~~json
[
]
~~~


Wire constraints:

~~~json
[
]
~~~

### Sketch 72

Native sketch summary:

~~~json
{
  "constraints": 0,
  "curves": 4,
  "dof": 0,
  "id": 72,
  "name": "d7_GlassStrip__Profile",
  "plane": {
    "origin": [
      0.0,
      0.0,
      0.0
    ],
    "x_dir": [
      1.0,
      0.0,
      0.0
    ],
    "y_dir": [
      0.0,
      0.0,
      -1.0
    ]
  },
  "points": 5,
  "profiles": 1,
  "status": "solved",
  "visible": false,
  "wires_ok": true
}
~~~


Frames, solver state and other native metadata:

~~~json
{
  "dof": 0,
  "failing": [],
  "fully_constrained": true,
  "id": 72,
  "name": "d7_GlassStrip__Profile",
  "planar_dof": 0,
  "plane": {
    "origin": [
      0.0,
      0.0,
      0.0
    ],
    "x_dir": [
      1.0,
      0.0,
      0.0
    ],
    "y_dir": [
      0.0,
      0.0,
      -1.0
    ]
  },
  "status": "solved",
  "visible": false,
  "wires_solve": null,
  "world_plane": {
    "origin": [
      0.0,
      0.0,
      12.0
    ],
    "x_dir": [
      1.0,
      0.0,
      0.0
    ],
    "y_dir": [
      0.0,
      0.0,
      -1.0
    ]
  }
}
~~~


Points:

~~~json
[
  {"at": [0.0, 0.0], "fixed": true, "fully_constrained": true, "id": "origin", "link": null, "world": [0.0, 0.0, 12.0]},
  {"at": [-422.0, 0.0], "fixed": true, "fixed_by": {"x": "-(opening_width / 2)"}, "fully_constrained": true, "id": "p1", "link": null, "world": [-422.0, 0.0, 12.0]},
  {"at": [422.0, 0.0], "fixed": true, "fixed_by": {"x": "opening_width / 2"}, "fully_constrained": true, "id": "p2", "link": null, "world": [422.0, 0.0, 12.0]},
  {"at": [410.0, -12.0], "fixed": true, "fixed_by": {"x": "(opening_width / 2) - (glazing_wood_width)", "y": "-(glazing_wood_width)"}, "fully_constrained": true, "id": "p3", "link": null, "world": [410.0, 0.0, 24.0]},
  {"at": [-410.0, -12.0], "fixed": true, "fixed_by": {"x": "(-(opening_width / 2)) + (glazing_wood_width)", "y": "-(glazing_wood_width)"}, "fully_constrained": true, "id": "p4", "link": null, "world": [-410.0, 0.0, 24.0]}
]
~~~


Curves:

~~~json
[
  {"construction": false, "end": "p2", "end_at": [422.0, 0.0], "fixed": false, "fully_constrained": true, "id": "a", "start": "p1", "start_at": [-422.0, 0.0], "type": "line"},
  {"construction": false, "end": "p3", "end_at": [410.0, -12.0], "fixed": false, "fully_constrained": true, "id": "b", "start": "p2", "start_at": [422.0, 0.0], "type": "line"},
  {"construction": false, "end": "p4", "end_at": [-410.0, -12.0], "fixed": false, "fully_constrained": true, "id": "c", "start": "p3", "start_at": [410.0, -12.0], "type": "line"},
  {"construction": false, "end": "p1", "end_at": [-422.0, 0.0], "fixed": false, "fully_constrained": true, "id": "d", "start": "p4", "start_at": [-410.0, -12.0], "type": "line"}
]
~~~


Constraints:

~~~json
[
]
~~~


Profiles:

~~~json
[
  {"area_mm2": 9984.0, "centroid_sketch": [0.0, -5.971153846153846], "curves": ["a", "d", "c", "b"], "holes": [], "index": 0}
]
~~~


Profiles 3d:

~~~json
[
]
~~~


Links:

~~~json
[
]
~~~


Wires:

~~~json
[
]
~~~


Wire constraints:

~~~json
[
]
~~~

### Sketch 77

Native sketch summary:

~~~json
{
  "constraints": 0,
  "curves": 4,
  "dof": 0,
  "id": 77,
  "name": "d8_GlassStrip_2__Profile",
  "plane": {
    "origin": [
      0.0,
      0.0,
      0.0
    ],
    "x_dir": [
      1.0,
      0.0,
      0.0
    ],
    "y_dir": [
      0.0,
      0.0,
      -1.0
    ]
  },
  "points": 5,
  "profiles": 1,
  "status": "solved",
  "visible": false,
  "wires_ok": true
}
~~~


Frames, solver state and other native metadata:

~~~json
{
  "dof": 0,
  "failing": [],
  "fully_constrained": true,
  "id": 77,
  "name": "d8_GlassStrip_2__Profile",
  "planar_dof": 0,
  "plane": {
    "origin": [
      0.0,
      0.0,
      0.0
    ],
    "x_dir": [
      1.0,
      0.0,
      0.0
    ],
    "y_dir": [
      0.0,
      0.0,
      -1.0
    ]
  },
  "status": "solved",
  "visible": false,
  "wires_solve": null,
  "world_plane": {
    "origin": [
      -422.0,
      0.0,
      193.0
    ],
    "x_dir": [
      6.123233995736766e-17,
      0.0,
      -1.0
    ],
    "y_dir": [
      -1.0,
      0.0,
      -6.123233995736766e-17
    ]
  }
}
~~~


Points:

~~~json
[
  {"at": [0.0, 0.0], "fixed": true, "fully_constrained": true, "id": "origin", "link": null, "world": [-422.0, 0.0, 193.0]},
  {"at": [-181.0, 0.0], "fixed": true, "fixed_by": {"x": "-(opening_height / 2)"}, "fully_constrained": true, "id": "p1", "link": null, "world": [-422.0, 0.0, 374.0]},
  {"at": [181.0, 0.0], "fixed": true, "fixed_by": {"x": "opening_height / 2"}, "fully_constrained": true, "id": "p2", "link": null, "world": [-422.0, 0.0, 12.0]},
  {"at": [169.0, -12.0], "fixed": true, "fixed_by": {"x": "(opening_height / 2) - (glazing_wood_width)", "y": "-(glazing_wood_width)"}, "fully_constrained": true, "id": "p3", "link": null, "world": [-410.0, 0.0, 24.0]},
  {"at": [-169.0, -12.0], "fixed": true, "fixed_by": {"x": "(-(opening_height / 2)) + (glazing_wood_width)", "y": "-(glazing_wood_width)"}, "fully_constrained": true, "id": "p4", "link": null, "world": [-410.0, 0.0, 362.0]}
]
~~~


Curves:

~~~json
[
  {"construction": false, "end": "p2", "end_at": [181.0, 0.0], "fixed": false, "fully_constrained": true, "id": "a", "start": "p1", "start_at": [-181.0, 0.0], "type": "line"},
  {"construction": false, "end": "p3", "end_at": [169.0, -12.0], "fixed": false, "fully_constrained": true, "id": "b", "start": "p2", "start_at": [181.0, 0.0], "type": "line"},
  {"construction": false, "end": "p4", "end_at": [-169.0, -12.0], "fixed": false, "fully_constrained": true, "id": "c", "start": "p3", "start_at": [169.0, -12.0], "type": "line"},
  {"construction": false, "end": "p1", "end_at": [-181.0, 0.0], "fixed": false, "fully_constrained": true, "id": "d", "start": "p4", "start_at": [-169.0, -12.0], "type": "line"}
]
~~~


Constraints:

~~~json
[
]
~~~


Profiles:

~~~json
[
  {"area_mm2": 4200.0, "centroid_sketch": [0.0, -5.9314285714285715], "curves": ["a", "d", "c", "b"], "holes": [], "index": 0}
]
~~~


Profiles 3d:

~~~json
[
]
~~~


Links:

~~~json
[
]
~~~


Wires:

~~~json
[
]
~~~


Wire constraints:

~~~json
[
]
~~~

## Component ownership and placements

Native component definitions below contain local occurrence transforms in native column order.
Derived placement matrices below are row-major matrices acting on column vectors.
Do not multiply world transforms twice or interpret repeated occurrences as new definitions.

Native component records:

~~~json
[
  {"bodies": [], "children": [{"component": 1, "grounded": false, "id": 2, "name": "HUB75Panels:1", "parent": 0, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]]}, {"component": 3, "grounded": false, "id": 4, "name": "WoodBoxFrame:1", "parent": 0, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]]}, {"component": 5, "grounded": false, "id": 6, "name": "CornerBrackets:1", "parent": 0, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]]}, {"component": 7, "grounded": false, "id": 8, "name": "WoodGlassFrame:1", "parent": 0, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]]}, {"component": 80, "grounded": false, "id": 81, "name": "Window:1", "parent": 0, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]]}], "construction": [], "features": [], "id": 0, "name": "model", "occurrences": [], "parent": null, "sketches": []},
  {"bodies": [], "children": [{"component": 9, "grounded": false, "id": 10, "name": "Hub75PanelBasic:1", "parent": 1, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 32.25, 33.14500000000001, 1.0]]}, {"component": 9, "grounded": false, "id": 13, "name": "Hub75PanelBasic:2", "parent": 1, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [-320.0, 32.25, 33.14500000000001, 1.0]]}, {"component": 9, "grounded": false, "id": 14, "name": "Hub75PanelBasic:3", "parent": 1, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [-160.0, 32.25, 33.14500000000001, 1.0]]}, {"component": 9, "grounded": false, "id": 15, "name": "Hub75PanelBasic:4", "parent": 1, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [160.0, 32.25, 33.14500000000001, 1.0]]}, {"component": 9, "grounded": false, "id": 16, "name": "Hub75PanelBasic:5", "parent": 1, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [320.0, 32.25, 33.14500000000001, 1.0]]}], "construction": [], "features": [], "id": 1, "name": "HUB75Panels", "occurrences": [{"component": 1, "grounded": false, "id": 2, "name": "HUB75Panels:1", "parent": 0, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]]}], "parent": 0, "sketches": []},
  {"bodies": [], "children": [{"component": 17, "grounded": false, "id": 18, "name": "Board:1", "parent": 3, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [-428.0, 0.0, 12.0, 1.0]]}, {"component": 17, "grounded": false, "id": 20, "name": "Board:2", "parent": 3, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [428.0, 0.0, 12.0, 1.0]]}, {"component": 21, "grounded": false, "id": 22, "name": "Board 2:1", "parent": 3, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]]}, {"component": 25, "grounded": false, "id": 26, "name": "Board 3:1", "parent": 3, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, -10.0, 374.0, 1.0]]}, {"component": 29, "grounded": false, "id": 30, "name": "Board 4:1", "parent": 3, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 100.0, 0.0, 1.0]]}], "construction": [], "features": [], "id": 3, "name": "WoodBoxFrame", "occurrences": [{"component": 3, "grounded": false, "id": 4, "name": "WoodBoxFrame:1", "parent": 0, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]]}], "parent": 0, "sketches": []},
  {"bodies": [], "children": [{"component": 32, "grounded": false, "id": 33, "name": "CornerBracket:1", "parent": 5, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [-434.0, 12.0, 386.0, 1.0]]}, {"component": 32, "grounded": false, "id": 63, "name": "CornerBracket:2", "parent": 5, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [-434.0, 88.0, 386.0, 1.0]]}, {"component": 32, "grounded": false, "id": 64, "name": "CornerBracket:3", "parent": 5, "transform": [[6.123233995736766e-17, 0.0, -1.0, 0.0], [0.0, 1.0, 0.0, 0.0], [1.0, 0.0, 6.123233995736766e-17, 0.0], [434.0, 12.0, 386.0, 1.0]]}, {"component": 32, "grounded": false, "id": 65, "name": "CornerBracket:4", "parent": 5, "transform": [[6.123233995736766e-17, 0.0, -1.0, 0.0], [0.0, 1.0, 0.0, 0.0], [1.0, 0.0, 6.123233995736766e-17, 0.0], [434.0, 88.0, 386.0, 1.0]]}, {"component": 32, "grounded": false, "id": 66, "name": "CornerBracket:5", "parent": 5, "transform": [[-1.0, 0.0, -1.2246467991473532e-16, 0.0], [0.0, 1.0, 0.0, 0.0], [1.2246467991473532e-16, 0.0, -1.0, 0.0], [434.0, 12.0, 0.0, 1.0]]}, {"component": 32, "grounded": false, "id": 67, "name": "CornerBracket:6", "parent": 5, "transform": [[-1.0, 0.0, -1.2246467991473532e-16, 0.0], [0.0, 1.0, 0.0, 0.0], [1.2246467991473532e-16, 0.0, -1.0, 0.0], [434.0, 88.0, 0.0, 1.0]]}, {"component": 32, "grounded": false, "id": 68, "name": "CornerBracket:7", "parent": 5, "transform": [[-1.8369701987210297e-16, 0.0, 1.0, 0.0], [0.0, 1.0, 0.0, 0.0], [-1.0, 0.0, -1.8369701987210297e-16, 0.0], [-434.0, 12.0, 0.0, 1.0]]}, {"component": 32, "grounded": false, "id": 69, "name": "CornerBracket:8", "parent": 5, "transform": [[-1.8369701987210297e-16, 0.0, 1.0, 0.0], [0.0, 1.0, 0.0, 0.0], [-1.0, 0.0, -1.8369701987210297e-16, 0.0], [-434.0, 88.0, 0.0, 1.0]]}], "construction": [], "features": [], "id": 5, "name": "CornerBrackets", "occurrences": [{"component": 5, "grounded": false, "id": 6, "name": "CornerBrackets:1", "parent": 0, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]]}], "parent": 0, "sketches": []},
  {"bodies": [], "children": [{"component": 70, "grounded": false, "id": 71, "name": "GlassStrip:1", "parent": 7, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 12.0, 1.0]]}, {"component": 70, "grounded": false, "id": 74, "name": "GlassStrip:2", "parent": 7, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, -1.0, 1.2246467991473532e-16, 0.0], [0.0, -1.2246467991473532e-16, -1.0, 0.0], [0.0, 12.0, 374.0, 1.0]]}, {"component": 75, "grounded": false, "id": 76, "name": "GlassStrip 2:1", "parent": 7, "transform": [[6.123233995736766e-17, 0.0, -1.0, 0.0], [0.0, 1.0, 0.0, 0.0], [1.0, 0.0, 6.123233995736766e-17, 0.0], [-422.0, 0.0, 193.0, 1.0]]}, {"component": 75, "grounded": false, "id": 79, "name": "GlassStrip 2:2", "parent": 7, "transform": [[6.123233995736766e-17, 0.0, 1.0, 0.0], [0.0, 1.0, 0.0, 0.0], [-1.0, 0.0, 6.123233995736766e-17, 0.0], [422.0, 0.0, 193.0, 1.0]]}], "construction": [], "features": [], "id": 7, "name": "WoodGlassFrame", "occurrences": [{"component": 7, "grounded": false, "id": 8, "name": "WoodGlassFrame:1", "parent": 0, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]]}], "parent": 0, "sketches": []},
  {"bodies": ["Hub75PanelBasic"], "children": [], "construction": [], "features": ["Extrude1"], "id": 9, "name": "Hub75PanelBasic", "occurrences": [{"component": 9, "grounded": false, "id": 10, "name": "Hub75PanelBasic:1", "parent": 1, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 32.25, 33.14500000000001, 1.0]]}, {"component": 9, "grounded": false, "id": 13, "name": "Hub75PanelBasic:2", "parent": 1, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [-320.0, 32.25, 33.14500000000001, 1.0]]}, {"component": 9, "grounded": false, "id": 14, "name": "Hub75PanelBasic:3", "parent": 1, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [-160.0, 32.25, 33.14500000000001, 1.0]]}, {"component": 9, "grounded": false, "id": 15, "name": "Hub75PanelBasic:4", "parent": 1, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [160.0, 32.25, 33.14500000000001, 1.0]]}, {"component": 9, "grounded": false, "id": 16, "name": "Hub75PanelBasic:5", "parent": 1, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [320.0, 32.25, 33.14500000000001, 1.0]]}], "parent": 1, "sketches": ["d1_Hub75PanelBasic__Profile"]},
  {"bodies": ["Board"], "children": [], "construction": [], "features": ["Box1"], "id": 17, "name": "Board", "occurrences": [{"component": 17, "grounded": false, "id": 18, "name": "Board:1", "parent": 3, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [-428.0, 0.0, 12.0, 1.0]]}, {"component": 17, "grounded": false, "id": 20, "name": "Board:2", "parent": 3, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [428.0, 0.0, 12.0, 1.0]]}], "parent": 3, "sketches": []},
  {"bodies": ["Board_2"], "children": [], "construction": [], "features": ["Box2", "Fillet1"], "id": 21, "name": "Board 2", "occurrences": [{"component": 21, "grounded": false, "id": 22, "name": "Board 2:1", "parent": 3, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]]}], "parent": 3, "sketches": []},
  {"bodies": ["Board_3"], "children": [], "construction": [], "features": ["Box3", "Fillet2"], "id": 25, "name": "Board 3", "occurrences": [{"component": 25, "grounded": false, "id": 26, "name": "Board 3:1", "parent": 3, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, -10.0, 374.0, 1.0]]}], "parent": 3, "sketches": []},
  {"bodies": ["Board_4"], "children": [], "construction": [], "features": ["Box4"], "id": 29, "name": "Board 4", "occurrences": [{"component": 29, "grounded": false, "id": 30, "name": "Board 4:1", "parent": 3, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 100.0, 0.0, 1.0]]}], "parent": 3, "sketches": []},
  {"bodies": ["CornerBracket"], "children": [], "construction": [], "features": ["Extrude2", "Fillet3", "Chamfer1", "Chamfer2", "Extrude3", "Extrude4", "Extrude5", "Extrude6", "Hole1", "Hole2", "Hole3", "Hole4", "Hole5", "Hole6", "Hole7", "Hole8", "Hole9", "Hole10", "Hole11", "Hole12", "Hole13", "Hole14", "Hole15", "Hole16"], "id": 32, "name": "CornerBracket", "occurrences": [{"component": 32, "grounded": false, "id": 33, "name": "CornerBracket:1", "parent": 5, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [-434.0, 12.0, 386.0, 1.0]]}, {"component": 32, "grounded": false, "id": 63, "name": "CornerBracket:2", "parent": 5, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [-434.0, 88.0, 386.0, 1.0]]}, {"component": 32, "grounded": false, "id": 64, "name": "CornerBracket:3", "parent": 5, "transform": [[6.123233995736766e-17, 0.0, -1.0, 0.0], [0.0, 1.0, 0.0, 0.0], [1.0, 0.0, 6.123233995736766e-17, 0.0], [434.0, 12.0, 386.0, 1.0]]}, {"component": 32, "grounded": false, "id": 65, "name": "CornerBracket:4", "parent": 5, "transform": [[6.123233995736766e-17, 0.0, -1.0, 0.0], [0.0, 1.0, 0.0, 0.0], [1.0, 0.0, 6.123233995736766e-17, 0.0], [434.0, 88.0, 386.0, 1.0]]}, {"component": 32, "grounded": false, "id": 66, "name": "CornerBracket:5", "parent": 5, "transform": [[-1.0, 0.0, -1.2246467991473532e-16, 0.0], [0.0, 1.0, 0.0, 0.0], [1.2246467991473532e-16, 0.0, -1.0, 0.0], [434.0, 12.0, 0.0, 1.0]]}, {"component": 32, "grounded": false, "id": 67, "name": "CornerBracket:6", "parent": 5, "transform": [[-1.0, 0.0, -1.2246467991473532e-16, 0.0], [0.0, 1.0, 0.0, 0.0], [1.2246467991473532e-16, 0.0, -1.0, 0.0], [434.0, 88.0, 0.0, 1.0]]}, {"component": 32, "grounded": false, "id": 68, "name": "CornerBracket:7", "parent": 5, "transform": [[-1.8369701987210297e-16, 0.0, 1.0, 0.0], [0.0, 1.0, 0.0, 0.0], [-1.0, 0.0, -1.8369701987210297e-16, 0.0], [-434.0, 12.0, 0.0, 1.0]]}, {"component": 32, "grounded": false, "id": 69, "name": "CornerBracket:8", "parent": 5, "transform": [[-1.8369701987210297e-16, 0.0, 1.0, 0.0], [0.0, 1.0, 0.0, 0.0], [-1.0, 0.0, -1.8369701987210297e-16, 0.0], [-434.0, 88.0, 0.0, 1.0]]}], "parent": 5, "sketches": ["d6_CornerBracket__Profile", "d6_CornerBracket__Horizontal tip relief +Y", "d6_CornerBracket__Horizontal tip relief -Y", "d6_CornerBracket__Vertical tip relief +Y", "d6_CornerBracket__Vertical tip relief -Y"]},
  {"bodies": ["GlassStrip"], "children": [], "construction": [], "features": ["Extrude7"], "id": 70, "name": "GlassStrip", "occurrences": [{"component": 70, "grounded": false, "id": 71, "name": "GlassStrip:1", "parent": 7, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 12.0, 1.0]]}, {"component": 70, "grounded": false, "id": 74, "name": "GlassStrip:2", "parent": 7, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, -1.0, 1.2246467991473532e-16, 0.0], [0.0, -1.2246467991473532e-16, -1.0, 0.0], [0.0, 12.0, 374.0, 1.0]]}], "parent": 7, "sketches": ["d7_GlassStrip__Profile"]},
  {"bodies": ["GlassStrip_2"], "children": [], "construction": [], "features": ["Extrude8"], "id": 75, "name": "GlassStrip 2", "occurrences": [{"component": 75, "grounded": false, "id": 76, "name": "GlassStrip 2:1", "parent": 7, "transform": [[6.123233995736766e-17, 0.0, -1.0, 0.0], [0.0, 1.0, 0.0, 0.0], [1.0, 0.0, 6.123233995736766e-17, 0.0], [-422.0, 0.0, 193.0, 1.0]]}, {"component": 75, "grounded": false, "id": 79, "name": "GlassStrip 2:2", "parent": 7, "transform": [[6.123233995736766e-17, 0.0, 1.0, 0.0], [0.0, 1.0, 0.0, 0.0], [-1.0, 0.0, 6.123233995736766e-17, 0.0], [422.0, 0.0, 193.0, 1.0]]}], "parent": 7, "sketches": ["d8_GlassStrip_2__Profile"]},
  {"bodies": ["Window"], "children": [], "construction": [], "features": ["Box5"], "id": 80, "name": "Window", "occurrences": [{"component": 80, "grounded": false, "id": 81, "name": "Window:1", "parent": 0, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]]}], "parent": 0, "sketches": []}
]
~~~


Derived component/occurrence inventory:

~~~json
{
  "definitions": [
    {
      "bodies": [],
      "construction": [],
      "features": [],
      "id": 0,
      "name": "model",
      "parent": null,
      "sketches": []
    },
    {
      "bodies": [],
      "construction": [],
      "features": [],
      "id": 1,
      "name": "HUB75Panels",
      "parent": 0,
      "sketches": []
    },
    {
      "bodies": [],
      "construction": [],
      "features": [],
      "id": 3,
      "name": "WoodBoxFrame",
      "parent": 0,
      "sketches": []
    },
    {
      "bodies": [],
      "construction": [],
      "features": [],
      "id": 5,
      "name": "CornerBrackets",
      "parent": 0,
      "sketches": []
    },
    {
      "bodies": [],
      "construction": [],
      "features": [],
      "id": 7,
      "name": "WoodGlassFrame",
      "parent": 0,
      "sketches": []
    },
    {
      "bodies": [
        "Hub75PanelBasic"
      ],
      "construction": [],
      "features": [
        "Extrude1"
      ],
      "id": 9,
      "name": "Hub75PanelBasic",
      "parent": 1,
      "sketches": [
        "d1_Hub75PanelBasic__Profile"
      ]
    },
    {
      "bodies": [
        "Board"
      ],
      "construction": [],
      "features": [
        "Box1"
      ],
      "id": 17,
      "name": "Board",
      "parent": 3,
      "sketches": []
    },
    {
      "bodies": [
        "Board_2"
      ],
      "construction": [],
      "features": [
        "Box2",
        "Fillet1"
      ],
      "id": 21,
      "name": "Board 2",
      "parent": 3,
      "sketches": []
    },
    {
      "bodies": [
        "Board_3"
      ],
      "construction": [],
      "features": [
        "Box3",
        "Fillet2"
      ],
      "id": 25,
      "name": "Board 3",
      "parent": 3,
      "sketches": []
    },
    {
      "bodies": [
        "Board_4"
      ],
      "construction": [],
      "features": [
        "Box4"
      ],
      "id": 29,
      "name": "Board 4",
      "parent": 3,
      "sketches": []
    },
    {
      "bodies": [
        "CornerBracket"
      ],
      "construction": [],
      "features": [
        "Extrude2",
        "Fillet3",
        "Chamfer1",
        "Chamfer2",
        "Extrude3",
        "Extrude4",
        "Extrude5",
        "Extrude6",
        "Hole1",
        "Hole2",
        "Hole3",
        "Hole4",
        "Hole5",
        "Hole6",
        "Hole7",
        "Hole8",
        "Hole9",
        "Hole10",
        "Hole11",
        "Hole12",
        "Hole13",
        "Hole14",
        "Hole15",
        "Hole16"
      ],
      "id": 32,
      "name": "CornerBracket",
      "parent": 5,
      "sketches": [
        "d6_CornerBracket__Profile",
        "d6_CornerBracket__Horizontal tip relief +Y",
        "d6_CornerBracket__Horizontal tip relief -Y",
        "d6_CornerBracket__Vertical tip relief +Y",
        "d6_CornerBracket__Vertical tip relief -Y"
      ]
    },
    {
      "bodies": [
        "GlassStrip"
      ],
      "construction": [],
      "features": [
        "Extrude7"
      ],
      "id": 70,
      "name": "GlassStrip",
      "parent": 7,
      "sketches": [
        "d7_GlassStrip__Profile"
      ]
    },
    {
      "bodies": [
        "GlassStrip_2"
      ],
      "construction": [],
      "features": [
        "Extrude8"
      ],
      "id": 75,
      "name": "GlassStrip 2",
      "parent": 7,
      "sketches": [
        "d8_GlassStrip_2__Profile"
      ]
    },
    {
      "bodies": [
        "Window"
      ],
      "construction": [],
      "features": [
        "Box5"
      ],
      "id": 80,
      "name": "Window",
      "parent": 0,
      "sketches": []
    }
  ],
  "evidence": [
    3
  ],
  "matrix_convention": "row-major, column vectors, translation in last column",
  "placements": [
    {
      "component": 1,
      "grounded": false,
      "id": 2,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "HUB75Panels:1",
      "parent": 0
    },
    {
      "component": 3,
      "grounded": false,
      "id": 4,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "WoodBoxFrame:1",
      "parent": 0
    },
    {
      "component": 5,
      "grounded": false,
      "id": 6,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "CornerBrackets:1",
      "parent": 0
    },
    {
      "component": 7,
      "grounded": false,
      "id": 8,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "WoodGlassFrame:1",
      "parent": 0
    },
    {
      "component": 80,
      "grounded": false,
      "id": 81,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "Window:1",
      "parent": 0
    },
    {
      "component": 9,
      "grounded": false,
      "id": 10,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          32.25
        ],
        [
          0.0,
          0.0,
          1.0,
          33.14500000000001
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "Hub75PanelBasic:1",
      "parent": 1
    },
    {
      "component": 9,
      "grounded": false,
      "id": 13,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          -320.0
        ],
        [
          0.0,
          1.0,
          0.0,
          32.25
        ],
        [
          0.0,
          0.0,
          1.0,
          33.14500000000001
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "Hub75PanelBasic:2",
      "parent": 1
    },
    {
      "component": 9,
      "grounded": false,
      "id": 14,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          -160.0
        ],
        [
          0.0,
          1.0,
          0.0,
          32.25
        ],
        [
          0.0,
          0.0,
          1.0,
          33.14500000000001
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "Hub75PanelBasic:3",
      "parent": 1
    },
    {
      "component": 9,
      "grounded": false,
      "id": 15,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          160.0
        ],
        [
          0.0,
          1.0,
          0.0,
          32.25
        ],
        [
          0.0,
          0.0,
          1.0,
          33.14500000000001
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "Hub75PanelBasic:4",
      "parent": 1
    },
    {
      "component": 9,
      "grounded": false,
      "id": 16,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          320.0
        ],
        [
          0.0,
          1.0,
          0.0,
          32.25
        ],
        [
          0.0,
          0.0,
          1.0,
          33.14500000000001
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "Hub75PanelBasic:5",
      "parent": 1
    },
    {
      "component": 17,
      "grounded": false,
      "id": 18,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          -428.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          12.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "Board:1",
      "parent": 3
    },
    {
      "component": 17,
      "grounded": false,
      "id": 20,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          428.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          12.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "Board:2",
      "parent": 3
    },
    {
      "component": 21,
      "grounded": false,
      "id": 22,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "Board 2:1",
      "parent": 3
    },
    {
      "component": 25,
      "grounded": false,
      "id": 26,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          -10.0
        ],
        [
          0.0,
          0.0,
          1.0,
          374.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "Board 3:1",
      "parent": 3
    },
    {
      "component": 29,
      "grounded": false,
      "id": 30,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          100.0
        ],
        [
          0.0,
          0.0,
          1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "Board 4:1",
      "parent": 3
    },
    {
      "component": 32,
      "grounded": false,
      "id": 33,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          -434.0
        ],
        [
          0.0,
          1.0,
          0.0,
          12.0
        ],
        [
          0.0,
          0.0,
          1.0,
          386.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "CornerBracket:1",
      "parent": 5
    },
    {
      "component": 32,
      "grounded": false,
      "id": 63,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          -434.0
        ],
        [
          0.0,
          1.0,
          0.0,
          88.0
        ],
        [
          0.0,
          0.0,
          1.0,
          386.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "CornerBracket:2",
      "parent": 5
    },
    {
      "component": 32,
      "grounded": false,
      "id": 64,
      "local_matrix": [
        [
          6.123233995736766e-17,
          0.0,
          1.0,
          434.0
        ],
        [
          0.0,
          1.0,
          0.0,
          12.0
        ],
        [
          -1.0,
          0.0,
          6.123233995736766e-17,
          386.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "CornerBracket:3",
      "parent": 5
    },
    {
      "component": 32,
      "grounded": false,
      "id": 65,
      "local_matrix": [
        [
          6.123233995736766e-17,
          0.0,
          1.0,
          434.0
        ],
        [
          0.0,
          1.0,
          0.0,
          88.0
        ],
        [
          -1.0,
          0.0,
          6.123233995736766e-17,
          386.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "CornerBracket:4",
      "parent": 5
    },
    {
      "component": 32,
      "grounded": false,
      "id": 66,
      "local_matrix": [
        [
          -1.0,
          0.0,
          1.2246467991473532e-16,
          434.0
        ],
        [
          0.0,
          1.0,
          0.0,
          12.0
        ],
        [
          -1.2246467991473532e-16,
          0.0,
          -1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "CornerBracket:5",
      "parent": 5
    },
    {
      "component": 32,
      "grounded": false,
      "id": 67,
      "local_matrix": [
        [
          -1.0,
          0.0,
          1.2246467991473532e-16,
          434.0
        ],
        [
          0.0,
          1.0,
          0.0,
          88.0
        ],
        [
          -1.2246467991473532e-16,
          0.0,
          -1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "CornerBracket:6",
      "parent": 5
    },
    {
      "component": 32,
      "grounded": false,
      "id": 68,
      "local_matrix": [
        [
          -1.8369701987210297e-16,
          0.0,
          -1.0,
          -434.0
        ],
        [
          0.0,
          1.0,
          0.0,
          12.0
        ],
        [
          1.0,
          0.0,
          -1.8369701987210297e-16,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "CornerBracket:7",
      "parent": 5
    },
    {
      "component": 32,
      "grounded": false,
      "id": 69,
      "local_matrix": [
        [
          -1.8369701987210297e-16,
          0.0,
          -1.0,
          -434.0
        ],
        [
          0.0,
          1.0,
          0.0,
          88.0
        ],
        [
          1.0,
          0.0,
          -1.8369701987210297e-16,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "CornerBracket:8",
      "parent": 5
    },
    {
      "component": 70,
      "grounded": false,
      "id": 71,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          12.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "GlassStrip:1",
      "parent": 7
    },
    {
      "component": 70,
      "grounded": false,
      "id": 74,
      "local_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          -1.0,
          -1.2246467991473532e-16,
          12.0
        ],
        [
          0.0,
          1.2246467991473532e-16,
          -1.0,
          374.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "GlassStrip:2",
      "parent": 7
    },
    {
      "component": 75,
      "grounded": false,
      "id": 76,
      "local_matrix": [
        [
          6.123233995736766e-17,
          0.0,
          1.0,
          -422.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          -1.0,
          0.0,
          6.123233995736766e-17,
          193.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "GlassStrip 2:1",
      "parent": 7
    },
    {
      "component": 75,
      "grounded": false,
      "id": 79,
      "local_matrix": [
        [
          6.123233995736766e-17,
          0.0,
          -1.0,
          422.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          1.0,
          0.0,
          6.123233995736766e-17,
          193.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ],
      "name": "GlassStrip 2:2",
      "parent": 7
    }
  ],
  "schema": "assembly/0.1",
  "world_paths": [
    {
      "component": 1,
      "name": "HUB75Panels:1",
      "occurrence": 2,
      "path": [
        2
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 9,
      "name": "Hub75PanelBasic:1",
      "occurrence": 10,
      "path": [
        2,
        10
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          32.25
        ],
        [
          0.0,
          0.0,
          1.0,
          33.14500000000001
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 9,
      "name": "Hub75PanelBasic:2",
      "occurrence": 13,
      "path": [
        2,
        13
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          -320.0
        ],
        [
          0.0,
          1.0,
          0.0,
          32.25
        ],
        [
          0.0,
          0.0,
          1.0,
          33.14500000000001
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 9,
      "name": "Hub75PanelBasic:3",
      "occurrence": 14,
      "path": [
        2,
        14
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          -160.0
        ],
        [
          0.0,
          1.0,
          0.0,
          32.25
        ],
        [
          0.0,
          0.0,
          1.0,
          33.14500000000001
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 9,
      "name": "Hub75PanelBasic:4",
      "occurrence": 15,
      "path": [
        2,
        15
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          160.0
        ],
        [
          0.0,
          1.0,
          0.0,
          32.25
        ],
        [
          0.0,
          0.0,
          1.0,
          33.14500000000001
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 9,
      "name": "Hub75PanelBasic:5",
      "occurrence": 16,
      "path": [
        2,
        16
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          320.0
        ],
        [
          0.0,
          1.0,
          0.0,
          32.25
        ],
        [
          0.0,
          0.0,
          1.0,
          33.14500000000001
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 3,
      "name": "WoodBoxFrame:1",
      "occurrence": 4,
      "path": [
        4
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 17,
      "name": "Board:1",
      "occurrence": 18,
      "path": [
        4,
        18
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          -428.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          12.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 17,
      "name": "Board:2",
      "occurrence": 20,
      "path": [
        4,
        20
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          428.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          12.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 21,
      "name": "Board 2:1",
      "occurrence": 22,
      "path": [
        4,
        22
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 25,
      "name": "Board 3:1",
      "occurrence": 26,
      "path": [
        4,
        26
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          -10.0
        ],
        [
          0.0,
          0.0,
          1.0,
          374.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 29,
      "name": "Board 4:1",
      "occurrence": 30,
      "path": [
        4,
        30
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          100.0
        ],
        [
          0.0,
          0.0,
          1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 5,
      "name": "CornerBrackets:1",
      "occurrence": 6,
      "path": [
        6
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 32,
      "name": "CornerBracket:1",
      "occurrence": 33,
      "path": [
        6,
        33
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          -434.0
        ],
        [
          0.0,
          1.0,
          0.0,
          12.0
        ],
        [
          0.0,
          0.0,
          1.0,
          386.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 32,
      "name": "CornerBracket:2",
      "occurrence": 63,
      "path": [
        6,
        63
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          -434.0
        ],
        [
          0.0,
          1.0,
          0.0,
          88.0
        ],
        [
          0.0,
          0.0,
          1.0,
          386.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 32,
      "name": "CornerBracket:3",
      "occurrence": 64,
      "path": [
        6,
        64
      ],
      "world_matrix": [
        [
          6.123233995736766e-17,
          0.0,
          1.0,
          434.0
        ],
        [
          0.0,
          1.0,
          0.0,
          12.0
        ],
        [
          -1.0,
          0.0,
          6.123233995736766e-17,
          386.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 32,
      "name": "CornerBracket:4",
      "occurrence": 65,
      "path": [
        6,
        65
      ],
      "world_matrix": [
        [
          6.123233995736766e-17,
          0.0,
          1.0,
          434.0
        ],
        [
          0.0,
          1.0,
          0.0,
          88.0
        ],
        [
          -1.0,
          0.0,
          6.123233995736766e-17,
          386.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 32,
      "name": "CornerBracket:5",
      "occurrence": 66,
      "path": [
        6,
        66
      ],
      "world_matrix": [
        [
          -1.0,
          0.0,
          1.2246467991473532e-16,
          434.0
        ],
        [
          0.0,
          1.0,
          0.0,
          12.0
        ],
        [
          -1.2246467991473532e-16,
          0.0,
          -1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 32,
      "name": "CornerBracket:6",
      "occurrence": 67,
      "path": [
        6,
        67
      ],
      "world_matrix": [
        [
          -1.0,
          0.0,
          1.2246467991473532e-16,
          434.0
        ],
        [
          0.0,
          1.0,
          0.0,
          88.0
        ],
        [
          -1.2246467991473532e-16,
          0.0,
          -1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 32,
      "name": "CornerBracket:7",
      "occurrence": 68,
      "path": [
        6,
        68
      ],
      "world_matrix": [
        [
          -1.8369701987210297e-16,
          0.0,
          -1.0,
          -434.0
        ],
        [
          0.0,
          1.0,
          0.0,
          12.0
        ],
        [
          1.0,
          0.0,
          -1.8369701987210297e-16,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 32,
      "name": "CornerBracket:8",
      "occurrence": 69,
      "path": [
        6,
        69
      ],
      "world_matrix": [
        [
          -1.8369701987210297e-16,
          0.0,
          -1.0,
          -434.0
        ],
        [
          0.0,
          1.0,
          0.0,
          88.0
        ],
        [
          1.0,
          0.0,
          -1.8369701987210297e-16,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 7,
      "name": "WoodGlassFrame:1",
      "occurrence": 8,
      "path": [
        8
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 70,
      "name": "GlassStrip:1",
      "occurrence": 71,
      "path": [
        8,
        71
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          12.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 70,
      "name": "GlassStrip:2",
      "occurrence": 74,
      "path": [
        8,
        74
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          -1.0,
          -1.2246467991473532e-16,
          12.0
        ],
        [
          0.0,
          1.2246467991473532e-16,
          -1.0,
          374.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 75,
      "name": "GlassStrip 2:1",
      "occurrence": 76,
      "path": [
        8,
        76
      ],
      "world_matrix": [
        [
          6.123233995736766e-17,
          0.0,
          1.0,
          -422.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          -1.0,
          0.0,
          6.123233995736766e-17,
          193.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 75,
      "name": "GlassStrip 2:2",
      "occurrence": 79,
      "path": [
        8,
        79
      ],
      "world_matrix": [
        [
          6.123233995736766e-17,
          0.0,
          -1.0,
          422.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          1.0,
          0.0,
          6.123233995736766e-17,
          193.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    },
    {
      "component": 80,
      "name": "Window:1",
      "occurrence": 81,
      "path": [
        81
      ],
      "world_matrix": [
        [
          1.0,
          0.0,
          0.0,
          0.0
        ],
        [
          0.0,
          1.0,
          0.0,
          0.0
        ],
        [
          0.0,
          0.0,
          1.0,
          0.0
        ],
        [
          0.0,
          0.0,
          0.0,
          1.0
        ]
      ]
    }
  ]
}
~~~

## Final geometry checks

These are measured final-state checks, not construction instructions or proof of equivalence.

Body measurements:

~~~json
[
  {"area_mm2": 614400.0, "bbox": {"max": [420.0, 16.0, 373.0], "min": [-420.0, 12.0, 13.0]}, "center_of_mass": [3.4737644859382675e-15, 14.0, 193.0], "closed": true, "edges": 12, "face_types": {"plane": 6}, "faces": 6, "kernel": {"edges": 12, "faces": 6, "shells": 1, "vertices": 8}, "measured_by": "smlib", "name": "Window", "notes": [], "vertices": 8, "visible": true, "volume_mm3": 1209600.0},
  {"area_mm2": 40343.293505963455, "bbox": {"max": [422.0, 12.0, 24.0], "min": [-422.0, 0.0, 12.0]}, "center_of_mass": [1.0476899499902866e-14, 6.0, 17.971153846153847], "closed": true, "edges": 12, "face_types": {"plane": 6}, "faces": 6, "kernel": {"edges": 12, "faces": 6, "shells": 1, "vertices": 8}, "measured_by": "smlib", "name": "GlassStrip", "notes": [], "vertices": 8, "visible": true, "volume_mm3": 119808.0},
  {"area_mm2": 40343.293505963455, "bbox": {"max": [422.0, 12.0, 374.0], "min": [-422.0, -1.7763568394002505e-15, 362.0]}, "center_of_mass": [1.1608745503812307e-14, 6.0, 368.02884615384613], "closed": true, "edges": 12, "face_types": {"plane": 6}, "faces": 6, "kernel": {"edges": 12, "faces": 6, "shells": 1, "vertices": 8}, "measured_by": "smlib", "name": "GlassStrip (WoodGlassFrame:1/GlassStrip:2)", "notes": [], "vertices": 8, "visible": true, "volume_mm3": 119808.00000000001},
  {"area_mm2": 17207.29350596345, "bbox": {"max": [-410.0, 12.0, 374.0], "min": [-422.0, 0.0, 12.0]}, "center_of_mass": [-416.06857142857143, 5.999999999999999, 193.0], "closed": true, "edges": 12, "face_types": {"plane": 6}, "faces": 6, "kernel": {"edges": 12, "faces": 6, "shells": 1, "vertices": 8}, "measured_by": "smlib", "name": "GlassStrip_2", "notes": [], "vertices": 8, "visible": true, "volume_mm3": 50400.00000000001},
  {"area_mm2": 17207.29350596345, "bbox": {"max": [422.0, 12.0, 374.0], "min": [410.0, 0.0, 12.0]}, "center_of_mass": [416.06857142857143, 5.999999999999999, 193.0], "closed": true, "edges": 12, "face_types": {"plane": 6}, "faces": 6, "kernel": {"edges": 12, "faces": 6, "shells": 1, "vertices": 8}, "measured_by": "smlib", "name": "GlassStrip_2 (WoodGlassFrame:1/GlassStrip 2:2)", "notes": [], "vertices": 8, "visible": true, "volume_mm3": 50400.00000000001},
  {"area_mm2": 9959.995887510557, "bbox": {"max": [-374.0, 24.0, 398.00000000000006], "min": [-446.00000000000006, 0.0, 326.0]}, "center_of_mass": [-423.59318091996255, 12.000000000000002, 375.5931809199625], "closed": true, "edges": 144, "face_types": {"cone": 6, "cylinder": 17, "plane": 43}, "faces": 66, "kernel": {"edges": 148, "faces": 66, "shells": 1, "vertices": 92}, "measured_by": "smlib", "name": "CornerBracket", "notes": [], "vertices": 88, "visible": true, "volume_mm3": 35136.384483490474},
  {"area_mm2": 9959.995887510562, "bbox": {"max": [-374.0, 100.0, 398.00000000000006], "min": [-446.00000000000006, 76.0, 326.0]}, "center_of_mass": [-423.59318091996255, 88.0, 375.59318091996255], "closed": true, "edges": 144, "face_types": {"cone": 6, "cylinder": 17, "plane": 43}, "faces": 66, "kernel": {"edges": 148, "faces": 66, "shells": 1, "vertices": 92}, "measured_by": "smlib", "name": "CornerBracket (CornerBrackets:1/CornerBracket:2)", "notes": [], "vertices": 88, "visible": true, "volume_mm3": 35136.384483490474},
  {"area_mm2": 9959.995887510559, "bbox": {"max": [446.00000000000006, 24.0, 398.0000000000001], "min": [374.0, 0.0, 326.0]}, "center_of_mass": [423.59318091996255, 12.0, 375.5931809199625], "closed": true, "edges": 144, "face_types": {"cone": 6, "cylinder": 17, "plane": 43}, "faces": 66, "kernel": {"edges": 148, "faces": 66, "shells": 1, "vertices": 92}, "measured_by": "smlib", "name": "CornerBracket (CornerBrackets:1/CornerBracket:3)", "notes": [], "vertices": 88, "visible": true, "volume_mm3": 35136.38448349049},
  {"area_mm2": 9959.995887510562, "bbox": {"max": [446.00000000000006, 100.0, 398.0000000000001], "min": [374.0, 76.0, 326.0]}, "center_of_mass": [423.59318091996255, 88.0, 375.5931809199625], "closed": true, "edges": 144, "face_types": {"cone": 6, "cylinder": 17, "plane": 43}, "faces": 66, "kernel": {"edges": 148, "faces": 66, "shells": 1, "vertices": 92}, "measured_by": "smlib", "name": "CornerBracket (CornerBrackets:1/CornerBracket:4)", "notes": [], "vertices": 88, "visible": true, "volume_mm3": 35136.38448349049},
  {"area_mm2": 9959.995887510562, "bbox": {"max": [446.00000000000006, 24.0, 60.00000000000001], "min": [374.0, 0.0, -12.000000000000007]}, "center_of_mass": [423.59318091996255, 11.999999999999998, 10.406819080037495], "closed": true, "edges": 144, "face_types": {"cone": 6, "cylinder": 17, "plane": 43}, "faces": 66, "kernel": {"edges": 148, "faces": 66, "shells": 1, "vertices": 92}, "measured_by": "smlib", "name": "CornerBracket (CornerBrackets:1/CornerBracket:5)", "notes": [], "vertices": 88, "visible": true, "volume_mm3": 35136.38448349049},
  {"area_mm2": 9959.995887510564, "bbox": {"max": [446.00000000000006, 100.0, 60.00000000000001], "min": [374.0, 76.0, -12.000000000000007]}, "center_of_mass": [423.59318091996255, 88.0, 10.406819080037497], "closed": true, "edges": 144, "face_types": {"cone": 6, "cylinder": 17, "plane": 43}, "faces": 66, "kernel": {"edges": 148, "faces": 66, "shells": 1, "vertices": 92}, "measured_by": "smlib", "name": "CornerBracket (CornerBrackets:1/CornerBracket:6)", "notes": [], "vertices": 88, "visible": true, "volume_mm3": 35136.38448349049},
  {"area_mm2": 9959.995887510562, "bbox": {"max": [-374.0, 24.0, 60.0], "min": [-446.00000000000006, 0.0, -12.000000000000002]}, "center_of_mass": [-423.59318091996255, 12.000000000000002, 10.406819080037472], "closed": true, "edges": 144, "face_types": {"cone": 6, "cylinder": 17, "plane": 43}, "faces": 66, "kernel": {"edges": 148, "faces": 66, "shells": 1, "vertices": 92}, "measured_by": "smlib", "name": "CornerBracket (CornerBrackets:1/CornerBracket:7)", "notes": [], "vertices": 88, "visible": true, "volume_mm3": 35136.38448349049},
  {"area_mm2": 9959.995887510566, "bbox": {"max": [-374.0, 100.0, 60.0], "min": [-446.0000000000001, 76.0, -12.000000000000002]}, "center_of_mass": [-423.59318091996255, 88.0, 10.406819080037478], "closed": true, "edges": 144, "face_types": {"cone": 6, "cylinder": 17, "plane": 43}, "faces": 66, "kernel": {"edges": 148, "faces": 66, "shells": 1, "vertices": 92}, "measured_by": "smlib", "name": "CornerBracket (CornerBrackets:1/CornerBracket:8)", "notes": [], "vertices": 88, "visible": true, "volume_mm3": 35136.384483490496},
  {"area_mm2": 83488.0, "bbox": {"max": [-422.0, 100.0, 374.0], "min": [-434.0, 0.0, 12.0]}, "center_of_mass": [-428.0, 50.0, 193.0], "closed": true, "edges": 12, "face_types": {"plane": 6}, "faces": 6, "kernel": {"edges": 12, "faces": 6, "shells": 1, "vertices": 8}, "measured_by": "smlib", "name": "Board", "notes": [], "vertices": 8, "visible": true, "volume_mm3": 434399.99999999994},
  {"area_mm2": 83488.0, "bbox": {"max": [434.0, 100.0, 374.0], "min": [422.0, 0.0, 12.0]}, "center_of_mass": [428.0, 50.0, 193.0], "closed": true, "edges": 12, "face_types": {"plane": 6}, "faces": 6, "kernel": {"edges": 12, "faces": 6, "shells": 1, "vertices": 8}, "measured_by": "smlib", "name": "Board (WoodBoxFrame:1/Board:2)", "notes": [], "vertices": 8, "visible": true, "volume_mm3": 434399.99999999994},
  {"area_mm2": 196474.90254389332, "bbox": {"max": [434.0, 100.0, 12.0], "min": [-434.0, 0.0, 0.0]}, "center_of_mass": [-3.3119646164966763e-16, 50.0, 6.003368950300441], "closed": true, "edges": 18, "face_types": {"cylinder": 2, "plane": 6}, "faces": 8, "kernel": {"edges": 18, "faces": 8, "shells": 1, "vertices": 12}, "measured_by": "smlib", "name": "Board_2", "notes": [], "vertices": 12, "visible": true, "volume_mm3": 1040913.2741228719},
  {"area_mm2": 231606.22995618058, "bbox": {"max": [434.0, 110.00000000000006, 386.0], "min": [-434.0, -10.0, 374.0]}, "center_of_mass": [-7.824258232503518e-15, 50.00000000000002, 379.99663104969954], "closed": true, "edges": 18, "face_types": {"cylinder": 2, "plane": 6}, "faces": 8, "kernel": {"edges": 18, "faces": 8, "shells": 1, "vertices": 12}, "measured_by": "smlib", "name": "Board_3", "notes": [], "vertices": 12, "visible": true, "volume_mm3": 1249095.9289474466},
  {"area_mm2": 671620.0, "bbox": {"max": [434.0, 109.0, 374.0], "min": [-434.0, 100.0, 0.0]}, "center_of_mass": [-1.9918994785740077e-14, 104.5, 187.0], "closed": true, "edges": 12, "face_types": {"plane": 6}, "faces": 6, "kernel": {"edges": 12, "faces": 6, "shells": 1, "vertices": 8}, "measured_by": "smlib", "name": "Board_4", "notes": [], "vertices": 8, "visible": true, "volume_mm3": 2921688.0},
  {"area_mm2": 116018.26400000001, "bbox": {"max": [79.85, 39.5, 352.855], "min": [-79.85, 25.0, 33.14500000000001]}, "center_of_mass": [-6.289860239549195e-16, 32.25, 193.0], "closed": true, "edges": 12, "face_types": {"plane": 6}, "faces": 6, "kernel": {"edges": 12, "faces": 6, "shells": 1, "vertices": 8}, "measured_by": "smlib", "name": "Hub75PanelBasic", "notes": [], "vertices": 8, "visible": true, "volume_mm3": 740336.4615},
  {"area_mm2": 116018.26400000001, "bbox": {"max": [-240.15, 39.5, 352.855], "min": [-399.85, 25.0, 33.14500000000001]}, "center_of_mass": [-320.0, 32.25, 193.0], "closed": true, "edges": 12, "face_types": {"plane": 6}, "faces": 6, "kernel": {"edges": 12, "faces": 6, "shells": 1, "vertices": 8}, "measured_by": "smlib", "name": "Hub75PanelBasic (HUB75Panels:1/Hub75PanelBasic:2)", "notes": [], "vertices": 8, "visible": true, "volume_mm3": 740336.4615000001},
  {"area_mm2": 116018.26400000001, "bbox": {"max": [-80.15, 39.5, 352.855], "min": [-239.85, 25.0, 33.14500000000001]}, "center_of_mass": [-160.0, 32.25, 193.0], "closed": true, "edges": 12, "face_types": {"plane": 6}, "faces": 6, "kernel": {"edges": 12, "faces": 6, "shells": 1, "vertices": 8}, "measured_by": "smlib", "name": "Hub75PanelBasic (HUB75Panels:1/Hub75PanelBasic:3)", "notes": [], "vertices": 8, "visible": true, "volume_mm3": 740336.4615},
  {"area_mm2": 116018.26400000002, "bbox": {"max": [239.85, 39.5, 352.855], "min": [80.15, 25.0, 33.14500000000001]}, "center_of_mass": [160.0, 32.25, 193.0], "closed": true, "edges": 12, "face_types": {"plane": 6}, "faces": 6, "kernel": {"edges": 12, "faces": 6, "shells": 1, "vertices": 8}, "measured_by": "smlib", "name": "Hub75PanelBasic (HUB75Panels:1/Hub75PanelBasic:4)", "notes": [], "vertices": 8, "visible": true, "volume_mm3": 740336.4615},
  {"area_mm2": 116018.26400000004, "bbox": {"max": [399.85, 39.5, 352.855], "min": [240.15, 25.0, 33.14500000000001]}, "center_of_mass": [320.0, 32.25, 193.0], "closed": true, "edges": 12, "face_types": {"plane": 6}, "faces": 6, "kernel": {"edges": 12, "faces": 6, "shells": 1, "vertices": 8}, "measured_by": "smlib", "name": "Hub75PanelBasic (HUB75Panels:1/Hub75PanelBasic:5)", "notes": [], "vertices": 8, "visible": true, "volume_mm3": 740336.4615000001}
]
~~~

## Observed patterns and optional suggestions

Suggestions are hypotheses for review, not instructions to change the design.
Preserve the captured design unless a redesign is explicitly requested.

Recognized native patterns:

~~~json
[
]
~~~


Modeling hints:

~~~json
[
  {"confidence": "observed", "entity": {"id": 11, "kind": "sketch", "name": "d1_Hub75PanelBasic__Profile"}, "evidence": [1, 46], "message": "Sketch has 8 remaining degrees of freedom; review whether intentional.", "rule": "sketch.remaining_dof", "severity": "suggestion"},
  {"confidence": "observed", "entity": {"id": 34, "kind": "sketch", "name": "d6_CornerBracket__Profile"}, "evidence": [1, 47], "message": "Sketch has 20 remaining degrees of freedom; review whether intentional.", "rule": "sketch.remaining_dof", "severity": "suggestion"},
  {"confidence": "observed", "entity": {"id": 39, "kind": "sketch", "name": "d6_CornerBracket__Horizontal tip relief +Y"}, "evidence": [1, 48], "message": "Sketch has 6 remaining degrees of freedom; review whether intentional.", "rule": "sketch.remaining_dof", "severity": "suggestion"},
  {"confidence": "observed", "entity": {"id": 41, "kind": "sketch", "name": "d6_CornerBracket__Horizontal tip relief -Y"}, "evidence": [1, 49], "message": "Sketch has 6 remaining degrees of freedom; review whether intentional.", "rule": "sketch.remaining_dof", "severity": "suggestion"},
  {"confidence": "observed", "entity": {"id": 43, "kind": "sketch", "name": "d6_CornerBracket__Vertical tip relief +Y"}, "evidence": [1, 50], "message": "Sketch has 6 remaining degrees of freedom; review whether intentional.", "rule": "sketch.remaining_dof", "severity": "suggestion"},
  {"confidence": "observed", "entity": {"id": 45, "kind": "sketch", "name": "d6_CornerBracket__Vertical tip relief -Y"}, "evidence": [1, 51], "message": "Sketch has 6 remaining degrees of freedom; review whether intentional.", "rule": "sketch.remaining_dof", "severity": "suggestion"}
]
~~~


Derived repeated design structure evidence (review only):

~~~json
{
  "capture_scope": "automatic",
  "confidence": "candidate",
  "coordinate_rounding_mm": 1e-06,
  "groups": [],
  "note": "Measured candidate families only; no inferred intent or geometry equivalence. Axis-aligned runs only; rotations, shape reflection and arbitrary direction patterns are not recognized.",
  "schema": "design-recognition/1",
  "skipped": [
    {
      "evidence": [
        1,
        5
      ],
      "feature_id": 12,
      "reason": "Not a repeatable body operation"
    },
    {
      "evidence": [
        1,
        13
      ],
      "feature_id": 35,
      "reason": "Not a repeatable body operation"
    },
    {
      "evidence": [
        1,
        42
      ],
      "feature_id": 73,
      "reason": "Not a repeatable body operation"
    },
    {
      "evidence": [
        1,
        44
      ],
      "feature_id": 78,
      "reason": "Not a repeatable body operation"
    }
  ],
  "source_sha256": "67e260c39f2d5fd3bab75a3b02f132dfe589e551d639d082b1b53f133f99934b"
}
~~~

## Reconstruction limits

Only the captured fields are described. Feature-specific omissions, uncaptured operations, appearances, drawings, configurations and unsupported relations may require additional inspection.
Do not assume complete coverage of the native document, exact feature dependencies, or recovery of the original parametric source. Verify the resulting model independently.
