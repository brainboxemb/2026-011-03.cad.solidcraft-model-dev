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

## Repeated design structures

Observed geometric similarities are candidates for shared parameters or patterns, not recovered design intent.

No repeated families recognized in the captured scope.


Skipped eligible operations: 1.
Measured candidate families only; no inferred intent or geometry equivalence. Axis-aligned runs only; rotations, shape reflection and arbitrary direction patterns are not recognized.

## Technical appendix

The following records preserve exact captured definitions and selectors. Read the guide above first.

### Source and coverage

Source identity and document units:

~~~json
{
  "captured_feature_ids": [
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    13,
    14
  ],
  "captured_sketch_ids": [
    3,
    6
  ],
  "marker": 12,
  "scope": "automatic",
  "source": {
    "engine": "solidcraft",
    "name": "model.sc",
    "sha256": "bf6a012eb397cf808d6561be4a27cc2a4a6462f98ab148d40b6d5dc3b7ff673e",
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
  {"comment": "", "display_value": 15.0, "error": null, "expression": "15", "favorite": false, "feature": "Extrude1", "input": "Distance", "name": "d1", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 15.0},
  {"comment": "", "display_value": 2.0, "error": null, "expression": "2", "favorite": false, "feature": "Fillet1", "input": "Radius", "name": "d2", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 2.0},
  {"comment": "", "display_value": 15.0, "error": null, "expression": "15", "favorite": false, "feature": "Extrude2", "input": "Distance", "name": "d3", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 15.0},
  {"comment": "", "display_value": 2.0, "error": null, "expression": "2", "favorite": false, "feature": "Fillet2", "input": "Radius", "name": "d4", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 2.0},
  {"comment": "", "display_value": 4.0, "error": null, "expression": "(8 mm) / 2", "favorite": false, "feature": "Cylinder1", "input": "Radius", "name": "d5", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 4.0},
  {"comment": "", "display_value": 26.0, "error": null, "expression": "26", "favorite": false, "feature": "Cylinder1", "input": "Height", "name": "d6", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 26.0},
  {"comment": "", "display_value": 1.5, "error": null, "expression": "1.5", "favorite": false, "feature": "Chamfer1", "input": "Distance", "name": "d7", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 1.5},
  {"comment": "", "display_value": 4.2, "error": null, "expression": "4.2", "favorite": false, "feature": "Hole1", "input": "Diameter", "name": "d8", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 4.2},
  {"comment": "", "display_value": 6.0, "error": null, "expression": "6", "favorite": false, "feature": "Hole1", "input": "Depth", "name": "d9", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 6.0},
  {"comment": "", "display_value": 6.2, "error": null, "expression": "6.2", "favorite": false, "feature": "Hole1", "input": "Countersink diameter", "name": "d10", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 6.2},
  {"comment": "", "display_value": 90.0, "error": null, "expression": "90", "favorite": false, "feature": "Hole1", "input": "Countersink angle", "name": "d11", "source": "feature", "unit": "deg", "used_by": [], "uses": [], "value": 90.0},
  {"comment": "", "display_value": 4.2, "error": null, "expression": "4.2", "favorite": false, "feature": "Hole2", "input": "Diameter", "name": "d12", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 4.2},
  {"comment": "", "display_value": 6.0, "error": null, "expression": "6", "favorite": false, "feature": "Hole2", "input": "Depth", "name": "d13", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 6.0},
  {"comment": "", "display_value": 4.8, "error": null, "expression": "4.8", "favorite": false, "feature": "Hole2", "input": "Countersink diameter", "name": "d14", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 4.8},
  {"comment": "", "display_value": 90.0, "error": null, "expression": "90", "favorite": false, "feature": "Hole2", "input": "Countersink angle", "name": "d15", "source": "feature", "unit": "deg", "used_by": [], "uses": [], "value": 90.0},
  {"comment": "", "display_value": 4.2, "error": null, "expression": "4.2", "favorite": false, "feature": "Hole3", "input": "Diameter", "name": "d16", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 4.2},
  {"comment": "", "display_value": 6.0, "error": null, "expression": "6", "favorite": false, "feature": "Hole3", "input": "Depth", "name": "d17", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 6.0},
  {"comment": "", "display_value": 6.2, "error": null, "expression": "6.2", "favorite": false, "feature": "Hole3", "input": "Countersink diameter", "name": "d18", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 6.2},
  {"comment": "", "display_value": 90.0, "error": null, "expression": "90", "favorite": false, "feature": "Hole3", "input": "Countersink angle", "name": "d19", "source": "feature", "unit": "deg", "used_by": [], "uses": [], "value": 90.0},
  {"comment": "", "display_value": 4.2, "error": null, "expression": "4.2", "favorite": false, "feature": "Hole4", "input": "Diameter", "name": "d20", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 4.2},
  {"comment": "", "display_value": 6.0, "error": null, "expression": "6", "favorite": false, "feature": "Hole4", "input": "Depth", "name": "d21", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 6.0},
  {"comment": "", "display_value": 4.8, "error": null, "expression": "4.8", "favorite": false, "feature": "Hole4", "input": "Countersink diameter", "name": "d22", "source": "feature", "unit": "mm", "used_by": [], "uses": [], "value": 4.8},
  {"comment": "", "display_value": 90.0, "error": null, "expression": "90", "favorite": false, "feature": "Hole4", "input": "Countersink angle", "name": "d23", "source": "feature", "unit": "deg", "used_by": [], "uses": [], "value": 90.0}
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

### Step 1 — feature 3

Native summary:

~~~json
{
  "id": 3,
  "name": "d1_WallHook__Sharp hook side profile",
  "type": "Sketch"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 1,
    "plane": {
      "name": "XZ",
      "type": "origin"
    }
  },
  "error": null,
  "id": 3,
  "inputs": [],
  "name": "d1_WallHook__Sharp hook side profile",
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

### Step 2 — feature 4

Native summary:

~~~json
{
  "id": 4,
  "name": "Extrude1",
  "type": "ExtrudeFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body_names": [
      "WallHook"
    ],
    "component": 1,
    "extent": {
      "convention": "total_distance",
      "direction": "symmetric",
      "distance": "15"
    },
    "operation": "new_body",
    "profiles": {
      "type": "all"
    },
    "sketch": 3
  },
  "error": null,
  "id": 4,
  "inputs": [
    {
      "expression": "15",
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

### Step 3 — feature 5

Native summary:

~~~json
{
  "id": 5,
  "name": "Fillet1",
  "type": "FilletFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body": "WallHook",
    "component": 1,
    "edges": [
      [
        0.0,
        0.0,
        0.0
      ],
      [
        6.0,
        0.0,
        0.0
      ],
      [
        32.0,
        0.0,
        26.0
      ],
      [
        32.0,
        0.0,
        42.0
      ],
      [
        26.0,
        0.0,
        42.0
      ],
      [
        26.0,
        0.0,
        32.0
      ],
      [
        6.0,
        0.0,
        32.0
      ],
      [
        6.0,
        0.0,
        57.0
      ],
      [
        0.0,
        0.0,
        57.0
      ]
    ],
    "radius": "2",
    "turn": "auto"
  },
  "error": null,
  "id": 5,
  "inputs": [
    {
      "expression": "2",
      "label": "Radius",
      "param": "d2",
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

### Step 4 — feature 6

Native summary:

~~~json
{
  "id": 6,
  "name": "d1_WallHook__Sharp triangular gusset window",
  "type": "Sketch"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 1,
    "plane": {
      "name": "XZ",
      "type": "origin"
    }
  },
  "error": null,
  "id": 6,
  "inputs": [],
  "name": "d1_WallHook__Sharp triangular gusset window",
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

### Step 5 — feature 7

Native summary:

~~~json
{
  "id": 7,
  "name": "Extrude2",
  "type": "ExtrudeFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 1,
    "extent": {
      "convention": "total_distance",
      "direction": "symmetric",
      "distance": "15"
    },
    "operation": "cut",
    "profiles": {
      "type": "all"
    },
    "sketch": 6,
    "targets": [
      "WallHook"
    ]
  },
  "error": null,
  "id": 7,
  "inputs": [
    {
      "expression": "15",
      "label": "Distance",
      "param": "d3",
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

### Step 6 — feature 8

Native summary:

~~~json
{
  "id": 8,
  "name": "Fillet2",
  "type": "FilletFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body": "WallHook",
    "component": 1,
    "edges": [
      [
        6.0,
        0.0,
        8.485281374238571
      ],
      [
        23.51471862576143,
        0.0,
        26.0
      ],
      [
        6.0,
        0.0,
        26.0
      ]
    ],
    "radius": "2",
    "turn": "auto"
  },
  "error": null,
  "id": 8,
  "inputs": [
    {
      "expression": "2",
      "label": "Radius",
      "param": "d4",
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

### Step 7 — feature 9

Native summary:

~~~json
{
  "id": 9,
  "name": "Cylinder1",
  "type": "CylinderFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "axis": [
      1.0,
      0.0,
      0.0
    ],
    "base": [
      6.0,
      0.0,
      17.0
    ],
    "component": 1,
    "height": "26",
    "operation": "cut",
    "participants": [
      "WallHook"
    ],
    "radius": "(8 mm) / 2"
  },
  "error": null,
  "id": 9,
  "inputs": [
    {
      "expression": "(8 mm) / 2",
      "label": "Radius",
      "param": "d5",
      "unit": "mm"
    },
    {
      "expression": "26",
      "label": "Height",
      "param": "d6",
      "unit": "mm"
    }
  ],
  "name": "Cylinder1",
  "omitted": [],
  "rolled_back": false,
  "suppressed": false,
  "type": "cylinder",
  "type_name": "CylinderFeature",
  "warning": null
}
~~~

### Step 8 — feature 10

Native summary:

~~~json
{
  "id": 10,
  "name": "Chamfer1",
  "type": "ChamferFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "body": "WallHook",
    "component": 1,
    "distance": "1.5",
    "edges": [
      [
        20.53405056603781,
        -7.5,
        24.76536686473018
      ],
      [
        6.585786437626903,
        -7.5,
        25.414213562373096
      ],
      [
        7.23463313526982,
        -7.5,
        11.465949433962187
      ],
      [
        25.414213562373096,
        -7.5,
        32.58578643762691
      ],
      [
        6.585786437626907,
        -7.5,
        32.58578643762691
      ],
      [
        6.0,
        -7.5,
        44.5
      ],
      [
        5.4142135623731,
        -7.5,
        56.4142135623731
      ],
      [
        3.0,
        -7.5,
        57.0
      ],
      [
        0.5857864376269004,
        -7.5,
        56.4142135623731
      ],
      [
        0.0,
        -7.5,
        28.5
      ],
      [
        0.585786437626905,
        -7.5,
        0.5857864376269051
      ],
      [
        3.585786437626905,
        -7.5,
        0.0
      ],
      [
        5.936939739983989,
        -7.500000000000001,
        0.15224093497742663
      ],
      [
        19.0,
        -7.5,
        13.0
      ],
      [
        31.847759065022572,
        -7.500000000000001,
        26.063060260016012
      ],
      [
        32.0,
        -7.5,
        33.41421356237309
      ],
      [
        31.414213562373092,
        -7.5,
        41.41421356237309
      ],
      [
        29.0,
        -7.5,
        42.0
      ],
      [
        26.58578643762691,
        -7.5,
        41.41421356237309
      ],
      [
        26.0,
        -7.5,
        37.0
      ],
      [
        16.0,
        -7.5,
        32.0
      ],
      [
        13.343145750507619,
        -7.5,
        26.0
      ],
      [
        14.757359312880716,
        -7.5,
        17.242640687119287
      ],
      [
        6.0,
        -7.5,
        18.656854249492383
      ],
      [
        20.53405056603781,
        7.5,
        24.76536686473018
      ],
      [
        6.585786437626903,
        7.5,
        25.414213562373096
      ],
      [
        7.23463313526982,
        7.499999999999998,
        11.465949433962187
      ],
      [
        25.414213562373096,
        7.5,
        32.58578643762691
      ],
      [
        6.585786437626907,
        7.5,
        32.58578643762691
      ],
      [
        16.0,
        7.5,
        32.0
      ],
      [
        26.0,
        7.5,
        37.0
      ],
      [
        26.58578643762691,
        7.5,
        41.41421356237309
      ],
      [
        29.0,
        7.5,
        42.0
      ],
      [
        31.414213562373092,
        7.5,
        41.41421356237309
      ],
      [
        32.0,
        7.5,
        33.41421356237309
      ],
      [
        31.847759065022572,
        7.499999999999999,
        26.063060260016012
      ],
      [
        19.0,
        7.5,
        13.0
      ],
      [
        5.936939739983989,
        7.500000000000001,
        0.15224093497742708
      ],
      [
        3.585786437626905,
        7.5,
        0.0
      ],
      [
        0.585786437626905,
        7.5,
        0.585786437626905
      ],
      [
        0.0,
        7.5,
        28.5
      ],
      [
        0.5857864376269004,
        7.5,
        56.4142135623731
      ],
      [
        3.0,
        7.5,
        57.0
      ],
      [
        5.4142135623731,
        7.5,
        56.4142135623731
      ],
      [
        6.0,
        7.5,
        44.5
      ],
      [
        6.0,
        7.5,
        18.656854249492383
      ],
      [
        14.757359312880716,
        7.5,
        17.242640687119287
      ],
      [
        13.343145750507619,
        7.5,
        26.0
      ]
    ]
  },
  "error": null,
  "id": 10,
  "inputs": [
    {
      "expression": "1.5",
      "label": "Distance",
      "param": "d7",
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

### Step 9 — feature 11

Native summary:

~~~json
{
  "id": 11,
  "name": "Hole1",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 1,
    "depth": "6",
    "diameter": "4.2",
    "direction": [
      -1.0,
      0.0,
      0.0
    ],
    "hole": {
      "cs_angle": "90",
      "cs_diameter": "6.2",
      "type": "countersink"
    },
    "participants": [
      "WallHook"
    ],
    "position": [
      6.0,
      0.0,
      47.0
    ]
  },
  "error": null,
  "id": 11,
  "inputs": [
    {
      "expression": "4.2",
      "label": "Diameter",
      "param": "d8",
      "unit": "mm"
    },
    {
      "expression": "6",
      "label": "Depth",
      "param": "d9",
      "unit": "mm"
    },
    {
      "expression": "6.2",
      "label": "Countersink diameter",
      "param": "d10",
      "unit": "mm"
    },
    {
      "expression": "90",
      "label": "Countersink angle",
      "param": "d11",
      "unit": "deg"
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

### Step 10 — feature 12

Native summary:

~~~json
{
  "id": 12,
  "name": "Hole2",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 1,
    "depth": "6",
    "diameter": "4.2",
    "direction": [
      1.0,
      0.0,
      0.0
    ],
    "hole": {
      "cs_angle": "90",
      "cs_diameter": "4.8",
      "type": "countersink"
    },
    "participants": [
      "WallHook"
    ],
    "position": [
      0.0,
      0.0,
      47.0
    ]
  },
  "error": null,
  "id": 12,
  "inputs": [
    {
      "expression": "4.2",
      "label": "Diameter",
      "param": "d12",
      "unit": "mm"
    },
    {
      "expression": "6",
      "label": "Depth",
      "param": "d13",
      "unit": "mm"
    },
    {
      "expression": "4.8",
      "label": "Countersink diameter",
      "param": "d14",
      "unit": "mm"
    },
    {
      "expression": "90",
      "label": "Countersink angle",
      "param": "d15",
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

### Step 11 — feature 13

Native summary:

~~~json
{
  "id": 13,
  "name": "Hole3",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 1,
    "depth": "6",
    "diameter": "4.2",
    "direction": [
      -1.0,
      0.0,
      0.0
    ],
    "hole": {
      "cs_angle": "90",
      "cs_diameter": "6.2",
      "type": "countersink"
    },
    "participants": [
      "WallHook"
    ],
    "position": [
      6.0,
      0.0,
      17.0
    ]
  },
  "error": null,
  "id": 13,
  "inputs": [
    {
      "expression": "4.2",
      "label": "Diameter",
      "param": "d16",
      "unit": "mm"
    },
    {
      "expression": "6",
      "label": "Depth",
      "param": "d17",
      "unit": "mm"
    },
    {
      "expression": "6.2",
      "label": "Countersink diameter",
      "param": "d18",
      "unit": "mm"
    },
    {
      "expression": "90",
      "label": "Countersink angle",
      "param": "d19",
      "unit": "deg"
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

### Step 12 — feature 14

Native summary:

~~~json
{
  "id": 14,
  "name": "Hole4",
  "type": "HoleFeature"
}
~~~


Native feature detail (definition, inputs, state, omissions):

~~~json
{
  "definition": {
    "component": 1,
    "depth": "6",
    "diameter": "4.2",
    "direction": [
      1.0,
      0.0,
      0.0
    ],
    "hole": {
      "cs_angle": "90",
      "cs_diameter": "4.8",
      "type": "countersink"
    },
    "participants": [
      "WallHook"
    ],
    "position": [
      0.0,
      0.0,
      17.0
    ]
  },
  "error": null,
  "id": 14,
  "inputs": [
    {
      "expression": "4.2",
      "label": "Diameter",
      "param": "d20",
      "unit": "mm"
    },
    {
      "expression": "6",
      "label": "Depth",
      "param": "d21",
      "unit": "mm"
    },
    {
      "expression": "4.8",
      "label": "Countersink diameter",
      "param": "d22",
      "unit": "mm"
    },
    {
      "expression": "90",
      "label": "Countersink angle",
      "param": "d23",
      "unit": "deg"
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

## Sketch reconstruction

Curve/point coordinates in the sketch plane are local 2D coordinates, not world XYZ.
Use origin + u*x_dir + v*y_dir with the corresponding plane frame.
Captured world points and world_plane are separate from component-local placement.
Keep curve IDs, endpoints, constraints, profiles and linked geometry together.

### Sketch 3

Native sketch summary:

~~~json
{
  "constraints": 1,
  "curves": 9,
  "dof": 16,
  "id": 3,
  "name": "d1_WallHook__Sharp hook side profile",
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
  "points": 10,
  "profiles": 1,
  "status": "solved",
  "visible": false,
  "wires_ok": true
}
~~~


Frames, solver state and other native metadata:

~~~json
{
  "dof": 16,
  "failing": [],
  "fully_constrained": false,
  "id": 3,
  "name": "d1_WallHook__Sharp hook side profile",
  "planar_dof": 16,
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
  }
}
~~~


Points:

~~~json
[
  {"at": [0.0, 0.0], "fixed": true, "fully_constrained": true, "id": "origin", "link": null, "world": [0.0, 0.0, 0.0]},
  {"at": [0.0, 0.0], "fixed": false, "fully_constrained": true, "id": "back_lower.start", "link": null, "world": [0.0, 0.0, 0.0]},
  {"at": [6.0, -0.0], "fixed": false, "fully_constrained": false, "id": "back_lower.end", "link": null, "world": [6.0, 0.0, 0.0]},
  {"at": [32.0, -26.0], "fixed": false, "fully_constrained": false, "id": "diagonal_lower.end", "link": null, "world": [32.0, 0.0, 26.0]},
  {"at": [32.0, -42.0], "fixed": false, "fully_constrained": false, "id": "diagonal_upper.end", "link": null, "world": [32.0, 0.0, 42.0]},
  {"at": [26.0, -42.0], "fixed": false, "fully_constrained": false, "id": "outer_tip_upper.end", "link": null, "world": [26.0, 0.0, 42.0]},
  {"at": [26.0, -32.0], "fixed": false, "fully_constrained": false, "id": "inner_tip_upper.end", "link": null, "world": [26.0, 0.0, 32.0]},
  {"at": [6.0, -32.0], "fixed": false, "fully_constrained": false, "id": "inner_tip_lower.end", "link": null, "world": [6.0, 0.0, 32.0]},
  {"at": [6.0, -57.0], "fixed": false, "fully_constrained": false, "id": "inner_back_corner.end", "link": null, "world": [6.0, 0.0, 57.0]},
  {"at": [0.0, -57.0], "fixed": false, "fully_constrained": false, "id": "back_upper_inner.end", "link": null, "world": [0.0, 0.0, 57.0]}
]
~~~


Curves:

~~~json
[
  {"construction": false, "end": "back_lower.end", "end_at": [6.0, -0.0], "fixed": false, "fully_constrained": false, "id": "back_lower", "start": "back_lower.start", "start_at": [0.0, 0.0], "type": "line"},
  {"construction": false, "end": "diagonal_lower.end", "end_at": [32.0, -26.0], "fixed": false, "fully_constrained": false, "id": "diagonal_lower", "start": "back_lower.end", "start_at": [6.0, -0.0], "type": "line"},
  {"construction": false, "end": "diagonal_upper.end", "end_at": [32.0, -42.0], "fixed": false, "fully_constrained": false, "id": "diagonal_upper", "start": "diagonal_lower.end", "start_at": [32.0, -26.0], "type": "line"},
  {"construction": false, "end": "outer_tip_upper.end", "end_at": [26.0, -42.0], "fixed": false, "fully_constrained": false, "id": "outer_tip_upper", "start": "diagonal_upper.end", "start_at": [32.0, -42.0], "type": "line"},
  {"construction": false, "end": "inner_tip_upper.end", "end_at": [26.0, -32.0], "fixed": false, "fully_constrained": false, "id": "inner_tip_upper", "start": "outer_tip_upper.end", "start_at": [26.0, -42.0], "type": "line"},
  {"construction": false, "end": "inner_tip_lower.end", "end_at": [6.0, -32.0], "fixed": false, "fully_constrained": false, "id": "inner_tip_lower", "start": "inner_tip_upper.end", "start_at": [26.0, -32.0], "type": "line"},
  {"construction": false, "end": "inner_back_corner.end", "end_at": [6.0, -57.0], "fixed": false, "fully_constrained": false, "id": "inner_back_corner", "start": "inner_tip_lower.end", "start_at": [6.0, -32.0], "type": "line"},
  {"construction": false, "end": "back_upper_inner.end", "end_at": [0.0, -57.0], "fixed": false, "fully_constrained": false, "id": "back_upper_inner", "start": "inner_back_corner.end", "start_at": [6.0, -57.0], "type": "line"},
  {"construction": false, "end": "back_lower.start", "end_at": [0.0, 0.0], "fixed": false, "fully_constrained": false, "id": "back_upper_outer", "start": "back_upper_inner.end", "start_at": [0.0, -57.0], "type": "line"}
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
  {"area_mm2": 896.0, "centroid_sketch": [11.927827380952381, -24.943824404761905], "curves": ["back_lower", "back_upper_outer", "back_upper_inner", "inner_back_corner", "inner_tip_lower", "inner_tip_upper", "outer_tip_upper", "diagonal_upper", "diagonal_lower"], "holes": [], "index": 0}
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

### Sketch 6

Native sketch summary:

~~~json
{
  "constraints": 0,
  "curves": 3,
  "dof": 6,
  "id": 6,
  "name": "d1_WallHook__Sharp triangular gusset window",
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
  "id": 6,
  "name": "d1_WallHook__Sharp triangular gusset window",
  "planar_dof": 6,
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
  }
}
~~~


Points:

~~~json
[
  {"at": [0.0, 0.0], "fixed": true, "fully_constrained": true, "id": "origin", "link": null, "world": [0.0, 0.0, 0.0]},
  {"at": [6.0, -8.485281374238571], "fixed": false, "fully_constrained": false, "id": "window_lower.start", "link": null, "world": [6.0, 0.0, 8.485281374238571]},
  {"at": [23.51471862576143, -26.0], "fixed": false, "fully_constrained": false, "id": "window_lower.end", "link": null, "world": [23.51471862576143, 0.0, 26.0]},
  {"at": [6.0, -26.0], "fixed": false, "fully_constrained": false, "id": "window_front.end", "link": null, "world": [6.0, 0.0, 26.0]}
]
~~~


Curves:

~~~json
[
  {"construction": false, "end": "window_lower.end", "end_at": [23.51471862576143, -26.0], "fixed": false, "fully_constrained": false, "id": "window_lower", "start": "window_lower.start", "start_at": [6.0, -8.485281374238571], "type": "line"},
  {"construction": false, "end": "window_front.end", "end_at": [6.0, -26.0], "fixed": false, "fully_constrained": false, "id": "window_front", "start": "window_lower.end", "start_at": [23.51471862576143, -26.0], "type": "line"},
  {"construction": false, "end": "window_lower.start", "end_at": [6.0, -8.485281374238571], "fixed": false, "fully_constrained": false, "id": "window_upper", "start": "window_front.end", "start_at": [6.0, -26.0], "type": "line"}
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
  {"area_mm2": 153.38268426979715, "centroid_sketch": [11.838239541920476, -20.16176045807952], "curves": ["window_lower", "window_upper", "window_front"], "holes": [], "index": 0}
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
  {"bodies": [], "children": [{"component": 1, "grounded": true, "id": 2, "name": "WallHook:1", "parent": 0, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]]}], "construction": [], "features": [], "id": 0, "name": "model", "occurrences": [], "parent": null, "sketches": []},
  {"bodies": ["WallHook"], "children": [], "construction": [], "features": ["Extrude1", "Fillet1", "Extrude2", "Fillet2", "Cylinder1", "Chamfer1", "Hole1", "Hole2", "Hole3", "Hole4"], "id": 1, "name": "WallHook", "occurrences": [{"component": 1, "grounded": true, "id": 2, "name": "WallHook:1", "parent": 0, "transform": [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]]}], "parent": 0, "sketches": ["d1_WallHook__Sharp hook side profile", "d1_WallHook__Sharp triangular gusset window"]}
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
      "bodies": [
        "WallHook"
      ],
      "construction": [],
      "features": [
        "Extrude1",
        "Fillet1",
        "Extrude2",
        "Fillet2",
        "Cylinder1",
        "Chamfer1",
        "Hole1",
        "Hole2",
        "Hole3",
        "Hole4"
      ],
      "id": 1,
      "name": "WallHook",
      "parent": 0,
      "sketches": [
        "d1_WallHook__Sharp hook side profile",
        "d1_WallHook__Sharp triangular gusset window"
      ]
    }
  ],
  "evidence": [
    3
  ],
  "matrix_convention": "row-major, column vectors, translation in last column",
  "placements": [
    {
      "component": 1,
      "grounded": true,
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
      "name": "WallHook:1",
      "parent": 0
    }
  ],
  "schema": "assembly/0.1",
  "world_paths": [
    {
      "component": 1,
      "name": "WallHook:1",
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
    }
  ]
}
~~~

## Final geometry checks

These are measured final-state checks, not construction instructions or proof of equivalence.

Body measurements:

~~~json
[
  {"area_mm2": 4646.092650563439, "bbox": {"max": [32.00000000000003, 7.50000000000001, 57.000000000000014], "min": [-2.873518416676876e-15, -7.5000000000000115, -6.217248937900877e-15]}, "center_of_mass": [11.85660429478154, 1.0285782944352041e-16, 25.964540672156755], "closed": true, "edges": 192, "face_types": {"cone": 28, "cylinder": 16, "plane": 38}, "faces": 82, "kernel": {"edges": 194, "faces": 82, "shells": 1, "vertices": 114}, "measured_by": "smlib", "name": "WallHook", "notes": [], "vertices": 112, "visible": true, "volume_mm3": 10142.262488640552}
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
  {"confidence": "observed", "entity": {"id": 3, "kind": "sketch", "name": "d1_WallHook__Sharp hook side profile"}, "evidence": [1, 16], "message": "Sketch has 16 remaining degrees of freedom; review whether intentional.", "rule": "sketch.remaining_dof", "severity": "suggestion"},
  {"confidence": "observed", "entity": {"id": 6, "kind": "sketch", "name": "d1_WallHook__Sharp triangular gusset window"}, "evidence": [1, 17], "message": "Sketch has 6 remaining degrees of freedom; review whether intentional.", "rule": "sketch.remaining_dof", "severity": "suggestion"}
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
      "feature_id": 4,
      "reason": "Not a repeatable body operation"
    }
  ],
  "source_sha256": "bf6a012eb397cf808d6561be4a27cc2a4a6462f98ab148d40b6d5dc3b7ff673e"
}
~~~

## Reconstruction limits

Only the captured fields are described. Feature-specific omissions, uncaptured operations, appearances, drawings, configurations and unsupported relations may require additional inspection.
Do not assume complete coverage of the native document, exact feature dependencies, or recovery of the original parametric source. Verify the resulting model independently.
