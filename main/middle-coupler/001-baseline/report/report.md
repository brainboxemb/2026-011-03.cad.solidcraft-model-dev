# CAD design analysis

Source: model.sc
SHA-256: 98d8b9768b8e27d8d4b4670709321a0dfa147a7ad61e5055c25eb2c657de4907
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
| Source path | main/models/hub75-frame-coupler-middle/model.sc |
| Native Git blob | b6d4fecc12856ee974ca2333df6068b58c7dfeb4 |

## Design overview

| Property | Value |
| --- | --- |
| Bodies | 1 |
| Timeline entries | 54 |
| Sketches | 21 |
| Native parameters | 70 |

**Body: Hub75FrameCouplerMiddle**

| Measured property | Value |
| --- | --- |
| World extent X × Y × Z (mm) | 80 × 9 × 80 |
| Volume (mm³) | 17806.96406607942 |
| Closed | true |

## Feature history — construction outline

Native timeline order. Step numbers are reading order; feature IDs are native references.

| Step | Feature | State | What happens |
| --- | --- | --- | --- |
| 1 | 3 — d1_Hub75FrameCouplerMiddle__Middle base profile | active | Draw sketch on offset; 24 captured curves. |
| 2 | 4 — Extrude1 | active | Extrude sketch 3 — new body, 3 mm, negative. |
| 3 | 5 — d1_Hub75FrameCouplerMiddle__Middle guide profile 1 | active | Draw sketch on offset; 10 captured curves. |
| 4 | 6 — Extrude2 | active | Extrude sketch 5 — join, 6.05 mm, positive. |
| 5 | 7 — d1_Hub75FrameCouplerMiddle__Middle guide profile 2 | active | Draw sketch on offset; 10 captured curves. |
| 6 | 8 — Extrude3 | active | Extrude sketch 7 — join, 6.05 mm, positive. |
| 7 | 9 — d1_Hub75FrameCouplerMiddle__Middle guide profile 3 | active | Draw sketch on offset; 10 captured curves. |
| 8 | 10 — Extrude4 | active | Extrude sketch 9 — join, 6.05 mm, positive. |
| 9 | 11 — d1_Hub75FrameCouplerMiddle__Middle guide profile 4 | active | Draw sketch on offset; 10 captured curves. |
| 10 | 12 — Extrude5 | active | Extrude sketch 11 — join, 6.05 mm, positive. |
| 11 | 13 — Cylinder1 | active | Cylinder cut — radius 7.45 mm, height 6.1 mm, axis [0.0,1.0,0.0]. |
| 12 | 14 — Cylinder2 | active | Cylinder cut — radius 7.45 mm, height 6.1 mm, axis [0.0,1.0,0.0]. |
| 13 | 15 — Cylinder3 | active | Cylinder cut — radius 1.7 mm, height 3.2 mm, axis [0.0,1.0,0.0]. |
| 14 | 16 — Cylinder4 | active | Cylinder cut — radius 2.1 mm, height 0.2 mm, axis [0.0,1.0,0.0]. |
| 15 | 17 — Cylinder5 | active | Cylinder cut — radius 4.7 mm, height 0.9 mm, axis [0.0,1.0,0.0]. |
| 16 | 18 — Cylinder6 | active | Cylinder cut — radius 1.7 mm, height 3.2 mm, axis [0.0,1.0,0.0]. |
| 17 | 19 — Cylinder7 | active | Cylinder cut — radius 2.1 mm, height 0.2 mm, axis [0.0,1.0,0.0]. |
| 18 | 20 — Cylinder8 | active | Cylinder cut — radius 4.7 mm, height 0.9 mm, axis [0.0,1.0,0.0]. |
| 19 | 21 — Cylinder9 | active | Cylinder join — radius 4.7 mm, height 2.4 mm, axis [0.0,1.0,0.0]. |
| 20 | 22 — Cylinder10 | active | Cylinder join — radius 1.05 mm, height 2 mm, axis [0.0,1.0,0.0]. |
| 21 | 23 — Cylinder11 | active | Cylinder join — radius 4.7 mm, height 2.4 mm, axis [0.0,1.0,0.0]. |
| 22 | 24 — Cylinder12 | active | Cylinder join — radius 1.05 mm, height 2 mm, axis [0.0,1.0,0.0]. |
| 23 | 25 — d1_Hub75FrameCouplerMiddle__middle seam guide slice 1 | active | Draw sketch on offset; 8 captured curves. |
| 24 | 26 — Extrude6 | active | Extrude sketch 25 — join, 0.263125 mm, positive. |
| 25 | 27 — d1_Hub75FrameCouplerMiddle__middle seam guide slice 2 | active | Draw sketch on offset; 8 captured curves. |
| 26 | 28 — Extrude7 | active | Extrude sketch 27 — join, 0.263125 mm, positive. |
| 27 | 29 — d1_Hub75FrameCouplerMiddle__middle seam guide slice 3 | active | Draw sketch on offset; 8 captured curves. |
| 28 | 30 — Extrude8 | active | Extrude sketch 29 — join, 0.263125 mm, positive. |
| 29 | 31 — d1_Hub75FrameCouplerMiddle__middle seam guide slice 4 | active | Draw sketch on offset; 8 captured curves. |
| 30 | 32 — Extrude9 | active | Extrude sketch 31 — join, 0.263125 mm, positive. |
| 31 | 33 — d1_Hub75FrameCouplerMiddle__middle seam guide slice 5 | active | Draw sketch on offset; 8 captured curves. |
| 32 | 34 — Extrude10 | active | Extrude sketch 33 — join, 0.263125 mm, positive. |
| 33 | 35 — d1_Hub75FrameCouplerMiddle__middle seam guide slice 6 | active | Draw sketch on offset; 8 captured curves. |
| 34 | 36 — Extrude11 | active | Extrude sketch 35 — join, 0.263125 mm, positive. |
| 35 | 37 — d1_Hub75FrameCouplerMiddle__middle seam guide slice 7 | active | Draw sketch on offset; 8 captured curves. |
| 36 | 38 — Extrude12 | active | Extrude sketch 37 — join, 0.263125 mm, positive. |
| 37 | 39 — d1_Hub75FrameCouplerMiddle__middle seam guide slice 8 | active | Draw sketch on offset; 8 captured curves. |
| 38 | 40 — Extrude13 | active | Extrude sketch 39 — join, 0.263125 mm, positive. |
| 39 | 41 — d1_Hub75FrameCouplerMiddle__middle seam guide slice 9 | active | Draw sketch on offset; 8 captured curves. |
| 40 | 42 — Extrude14 | active | Extrude sketch 41 — join, 0.263125 mm, positive. |
| 41 | 43 — d1_Hub75FrameCouplerMiddle__middle seam guide slice 10 | active | Draw sketch on offset; 8 captured curves. |
| 42 | 44 — Extrude15 | active | Extrude sketch 43 — join, 0.263125 mm, positive. |
| 43 | 45 — d1_Hub75FrameCouplerMiddle__middle seam guide slice 11 | active | Draw sketch on offset; 8 captured curves. |
| 44 | 46 — Extrude16 | active | Extrude sketch 45 — join, 0.263125 mm, positive. |
| 45 | 47 — d1_Hub75FrameCouplerMiddle__middle seam guide slice 12 | active | Draw sketch on offset; 8 captured curves. |
| 46 | 48 — Extrude17 | active | Extrude sketch 47 — join, 0.263125 mm, positive. |
| 47 | 49 — d1_Hub75FrameCouplerMiddle__middle seam guide slice 13 | active | Draw sketch on offset; 8 captured curves. |
| 48 | 50 — Extrude18 | active | Extrude sketch 49 — join, 0.263125 mm, positive. |
| 49 | 51 — d1_Hub75FrameCouplerMiddle__middle seam guide slice 14 | active | Draw sketch on offset; 8 captured curves. |
| 50 | 52 — Extrude19 | active | Extrude sketch 51 — join, 0.263125 mm, positive. |
| 51 | 53 — d1_Hub75FrameCouplerMiddle__middle seam guide slice 15 | active | Draw sketch on offset; 8 captured curves. |
| 52 | 54 — Extrude20 | active | Extrude sketch 53 — join, 0.263125 mm, positive. |
| 53 | 55 — d1_Hub75FrameCouplerMiddle__middle seam guide slice 16 | active | Draw sketch on offset; 8 captured curves. |
| 54 | 56 — Extrude21 | active | Extrude sketch 55 — join, 0.263125 mm, positive. |

## Step-by-step construction

### Step 1 — feature 3: d1_Hub75FrameCouplerMiddle__Middle base profile

Draw sketch on offset; 24 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | -(mid_size - (mid_size) + 14.5 mm) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d1 | -(mid_size - (mid_size) + 14.5 mm) | -14.5 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 3 — captured geometry](sketches/sketch-3.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc, a5:arc, a6:arc, a7:arc, a8:arc, a9:arc, a10:arc, a11:arc, a12:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-14.5,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-14.5,0.0] |
| P1 | p1 | [-10.8766,-34.0] | [-10.8766,-14.5,34.0] |
| P2 | p2 | [-16.8766,-34.0] | [-16.8766,-14.5,34.0] |
| P3 | p3 | [-10.8766,-40.0] | [-10.8766,-14.5,40.0] |
| P4 | p4 | [-10.8766,-40.0] | [-10.8766,-14.5,40.0] |
| P5 | p5 | [10.8766,-40.0] | [10.8766,-14.5,40.0] |
| P6 | p6 | [10.8766,-34.0] | [10.8766,-14.5,34.0] |
| P7 | p7 | [10.8766,-40.0] | [10.8766,-14.5,40.0] |
| P8 | p8 | [16.8766,-34.0] | [16.8766,-14.5,34.0] |
| P9 | p9 | [16.8766,-34.0] | [16.8766,-14.5,34.0] |
| P10 | p10 | [16.8766,-24.240939999999995] | [16.8766,-14.5,24.240939999999995] |
| P11 | p11 | [26.8766,-24.240940000000002] | [26.8766,-14.5,24.240940000000002] |
| P12 | p12 | [16.8766,-24.240939999999995] | [16.8766,-14.5,24.240939999999995] |
| P13 | p13 | [26.8766,-14.240939999999995] | [26.8766,-14.5,14.240939999999995] |
| P14 | p14 | [26.8766,-14.240939999999995] | [26.8766,-14.5,14.240939999999995] |
| P15 | p15 | [34.0,-14.240939999999995] | [34.0,-14.5,14.240939999999995] |
| P16 | p16 | [34.0,-8.24094] | [34.0,-14.5,8.24094] |
| P17 | p17 | [34.0,-14.240939999999995] | [34.0,-14.5,14.240939999999995] |
| P18 | p18 | [40.0,-8.240939999999995] | [40.0,-14.5,8.240939999999995] |
| P19 | p19 | [40.0,-8.240939999999995] | [40.0,-14.5,8.240939999999995] |
| P20 | p20 | [40.0,8.240939999999995] | [40.0,-14.5,-8.240939999999995] |
| P21 | p21 | [34.0,8.24094] | [34.0,-14.5,-8.24094] |
| P22 | p22 | [40.0,8.240939999999995] | [40.0,-14.5,-8.240939999999995] |
| P23 | p23 | [34.0,14.240939999999995] | [34.0,-14.5,-14.240939999999995] |
| P24 | p24 | [34.0,14.240939999999995] | [34.0,-14.5,-14.240939999999995] |
| P25 | p25 | [26.8766,14.240939999999995] | [26.8766,-14.5,-14.240939999999995] |
| P26 | p26 | [26.8766,24.240940000000002] | [26.8766,-14.5,-24.240940000000002] |
| P27 | p27 | [26.8766,14.240939999999995] | [26.8766,-14.5,-14.240939999999995] |
| P28 | p28 | [16.8766,24.240939999999995] | [16.8766,-14.5,-24.240939999999995] |
| P29 | p29 | [16.8766,24.240939999999995] | [16.8766,-14.5,-24.240939999999995] |
| P30 | p30 | [16.8766,34.0] | [16.8766,-14.5,-34.0] |
| P31 | p31 | [10.8766,34.0] | [10.8766,-14.5,-34.0] |
| P32 | p32 | [16.8766,34.0] | [16.8766,-14.5,-34.0] |
| P33 | p33 | [10.8766,40.0] | [10.8766,-14.5,-40.0] |
| P34 | p34 | [10.8766,40.0] | [10.8766,-14.5,-40.0] |
| P35 | p35 | [-10.8766,40.0] | [-10.8766,-14.5,-40.0] |
| P36 | p36 | [-10.8766,34.0] | [-10.8766,-14.5,-34.0] |
| P37 | p37 | [-10.8766,40.0] | [-10.8766,-14.5,-40.0] |
| P38 | p38 | [-16.8766,34.0] | [-16.8766,-14.5,-34.0] |
| P39 | p39 | [-16.8766,34.0] | [-16.8766,-14.5,-34.0] |
| P40 | p40 | [-16.8766,24.240939999999995] | [-16.8766,-14.5,-24.240939999999995] |
| P41 | p41 | [-26.8766,24.240940000000002] | [-26.8766,-14.5,-24.240940000000002] |
| P42 | p42 | [-16.8766,24.240939999999995] | [-16.8766,-14.5,-24.240939999999995] |
| P43 | p43 | [-26.8766,14.240939999999995] | [-26.8766,-14.5,-14.240939999999995] |
| P44 | p44 | [-26.8766,14.240939999999995] | [-26.8766,-14.5,-14.240939999999995] |
| P45 | p45 | [-34.0,14.240939999999995] | [-34.0,-14.5,-14.240939999999995] |
| P46 | p46 | [-34.0,8.24094] | [-34.0,-14.5,-8.24094] |
| P47 | p47 | [-34.0,14.240939999999995] | [-34.0,-14.5,-14.240939999999995] |
| P48 | p48 | [-40.0,8.240939999999995] | [-40.0,-14.5,-8.240939999999995] |
| P49 | p49 | [-40.0,8.240939999999995] | [-40.0,-14.5,-8.240939999999995] |
| P50 | p50 | [-40.0,-8.240939999999995] | [-40.0,-14.5,8.240939999999995] |
| P51 | p51 | [-34.0,-8.24094] | [-34.0,-14.5,8.24094] |
| P52 | p52 | [-40.0,-8.240939999999995] | [-40.0,-14.5,8.240939999999995] |
| P53 | p53 | [-34.0,-14.240939999999995] | [-34.0,-14.5,14.240939999999995] |
| P54 | p54 | [-34.0,-14.240939999999995] | [-34.0,-14.5,14.240939999999995] |
| P55 | p55 | [-26.8766,-14.240939999999995] | [-26.8766,-14.5,14.240939999999995] |
| P56 | p56 | [-26.8766,-24.240940000000002] | [-26.8766,-14.5,24.240940000000002] |
| P57 | p57 | [-26.8766,-14.240939999999995] | [-26.8766,-14.5,14.240939999999995] |
| P58 | p58 | [-16.8766,-24.240939999999995] | [-16.8766,-14.5,24.240939999999995] |
| P59 | p59 | [-16.8766,-24.240939999999995] | [-16.8766,-14.5,24.240939999999995] |
| P60 | p60 | [-16.8766,-34.0] | [-16.8766,-14.5,34.0] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "p1"; center_at: [-10.8766,-34.0]; end: "p3"; end_at: [-10.8766,-40.0]; radius: 6.0; start: "p2"; start_at: [-16.8766,-34.0] | false |
| l1 | line | P4 → P5 | false |
| a2 | arc | center: "p6"; center_at: [10.8766,-34.0]; end: "p8"; end_at: [16.8766,-34.0]; radius: 6.0; start: "p7"; start_at: [10.8766,-40.0] | false |
| l2 | line | P9 → P10 | false |
| a3 | arc | center: "p11"; center_at: [26.8766,-24.240940000000002]; end: "p12"; end_at: [16.8766,-24.240939999999995]; radius: 10.000000000000007; start: "p13"; start_at: [26.8766,-14.240939999999995] | false |
| l3 | line | P14 → P15 | false |
| a4 | arc | center: "p16"; center_at: [34.0,-8.24094]; end: "p18"; end_at: [40.0,-8.240939999999995]; radius: 5.999999999999995; start: "p17"; start_at: [34.0,-14.240939999999995] | false |
| l4 | line | P19 → P20 | false |
| a5 | arc | center: "p21"; center_at: [34.0,8.24094]; end: "p23"; end_at: [34.0,14.240939999999995]; radius: 6.0; start: "p22"; start_at: [40.0,8.240939999999995] | false |
| l5 | line | P24 → P25 | false |
| a6 | arc | center: "p26"; center_at: [26.8766,24.240940000000002]; end: "p27"; end_at: [26.8766,14.240939999999995]; radius: 10.0; start: "p28"; start_at: [16.8766,24.240939999999995] | false |
| l6 | line | P29 → P30 | false |
| a7 | arc | center: "p31"; center_at: [10.8766,34.0]; end: "p33"; end_at: [10.8766,40.0]; radius: 6.0; start: "p32"; start_at: [16.8766,34.0] | false |
| l7 | line | P34 → P35 | false |
| a8 | arc | center: "p36"; center_at: [-10.8766,34.0]; end: "p38"; end_at: [-16.8766,34.0]; radius: 6.0; start: "p37"; start_at: [-10.8766,40.0] | false |
| l8 | line | P39 → P40 | false |
| a9 | arc | center: "p41"; center_at: [-26.8766,24.240940000000002]; end: "p42"; end_at: [-16.8766,24.240939999999995]; radius: 10.000000000000007; start: "p43"; start_at: [-26.8766,14.240939999999995] | false |
| l9 | line | P44 → P45 | false |
| a10 | arc | center: "p46"; center_at: [-34.0,8.24094]; end: "p48"; end_at: [-40.0,8.240939999999995]; radius: 5.999999999999995; start: "p47"; start_at: [-34.0,14.240939999999995] | false |
| l10 | line | P49 → P50 | false |
| a11 | arc | center: "p51"; center_at: [-34.0,-8.24094]; end: "p53"; end_at: [-34.0,-14.240939999999995]; radius: 6.0; start: "p52"; start_at: [-40.0,-8.240939999999995] | false |
| l11 | line | P54 → P55 | false |
| a12 | arc | center: "p56"; center_at: [-26.8766,-24.240940000000002]; end: "p57"; end_at: [-26.8766,-14.240939999999995]; radius: 10.0; start: "p58"; start_at: [-16.8766,-24.240939999999995] | false |
| l12 | line | P59 → P60 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.


### Step 2 — feature 4: Extrude1

Extrude sketch 3 — new body, 3 mm, negative.

State: **active**.

| Property | Captured value |
| --- | --- |
| Result body names | ["Hub75FrameCouplerMiddle"] |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | negative |
| Extent / Distance expression | mid_base |
| Operation | new_body |
| Profiles / Type | all |
| Source sketch ID | 3 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d2 | mid_base | 3.0 | mm |

### Step 3 — feature 5: d1_Hub75FrameCouplerMiddle__Middle guide profile 1

Draw sketch on offset; 10 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | (-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d3 | (-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm | -14.55 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 5 — captured geometry](sketches/sketch-5.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc, a5:arc, a6:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-14.55,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-14.55,0.0] |
| P1 | p1 | [-36.82842712474619,11.74094] | [-36.82842712474619,-14.55,-11.74094] |
| P2 | p2 | [-36.82842712474619,10.240939999999995] | [-36.82842712474619,-14.55,-10.240939999999995] |
| P3 | p3 | [-37.77123616632825,12.907606666666652] | [-37.77123616632825,-14.55,-12.907606666666652] |
| P4 | p4 | [-34.0,8.24094] | [-34.0,-14.55,-8.24094] |
| P5 | p5 | [-37.77123616632825,12.907606666666652] | [-37.77123616632825,-14.55,-12.907606666666652] |
| P6 | p6 | [-34.0,14.240939999999995] | [-34.0,-14.55,-14.240939999999995] |
| P7 | p7 | [-34.0,14.240939999999995] | [-34.0,-14.55,-14.240939999999995] |
| P8 | p8 | [-26.8766,14.240939999999995] | [-26.8766,-14.55,-14.240939999999995] |
| P9 | p9 | [-26.8766,24.240940000000002] | [-26.8766,-14.55,-24.240940000000002] |
| P10 | p10 | [-26.8766,14.240939999999995] | [-26.8766,-14.55,-14.240939999999995] |
| P11 | p11 | [-16.8766,24.240939999999995] | [-16.8766,-14.55,-24.240939999999995] |
| P12 | p12 | [-16.8766,24.240939999999995] | [-16.8766,-14.55,-24.240939999999995] |
| P13 | p13 | [-16.8766,34.0] | [-16.8766,-14.55,-34.0] |
| P14 | p14 | [-10.8766,34.0] | [-10.8766,-14.55,-34.0] |
| P15 | p15 | [-16.8766,34.0] | [-16.8766,-14.55,-34.0] |
| P16 | p16 | [-15.543266666666668,37.77123616632825] | [-15.543266666666668,-14.55,-37.77123616632825] |
| P17 | p17 | [-14.3766,36.82842712474619] | [-14.3766,-14.55,-36.82842712474619] |
| P18 | p18 | [-15.543266666666668,37.77123616632825] | [-15.543266666666668,-14.55,-37.77123616632825] |
| P19 | p19 | [-12.8766,36.828427124746185] | [-12.8766,-14.55,-36.828427124746185] |
| P20 | p20 | [-12.8766,36.828427124746185] | [-12.8766,-14.55,-36.828427124746185] |
| P21 | p21 | [-12.8766,14.981560000000002] | [-12.8766,-14.55,-14.981560000000002] |
| P22 | p22 | [-17.61722,14.98156] | [-17.61722,-14.55,-14.98156] |
| P23 | p23 | [-12.8766,14.981560000000002] | [-12.8766,-14.55,-14.981560000000002] |
| P24 | p24 | [-17.61722,10.240939999999995] | [-17.61722,-14.55,-10.240939999999995] |
| P25 | p25 | [-17.61722,10.240939999999995] | [-17.61722,-14.55,-10.240939999999995] |
| P26 | p26 | [-36.82842712474619,10.240939999999995] | [-36.82842712474619,-14.55,-10.240939999999995] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "p1"; center_at: [-36.82842712474619,11.74094]; end: "p2"; end_at: [-36.82842712474619,10.240939999999995]; radius: 1.4999999999999858; start: "p3"; start_at: [-37.77123616632825,12.907606666666652] | false |
| a2 | arc | center: "p4"; center_at: [-34.0,8.24094]; end: "p5"; end_at: [-37.77123616632825,12.907606666666652]; radius: 5.999999999999995; start: "p6"; start_at: [-34.0,14.240939999999995] | false |
| l1 | line | P7 → P8 | false |
| a3 | arc | center: "p9"; center_at: [-26.8766,24.240940000000002]; end: "p11"; end_at: [-16.8766,24.240939999999995]; radius: 10.000000000000007; start: "p10"; start_at: [-26.8766,14.240939999999995] | false |
| l2 | line | P12 → P13 | false |
| a4 | arc | center: "p14"; center_at: [-10.8766,34.0]; end: "p15"; end_at: [-16.8766,34.0]; radius: 5.999999999999999; start: "p16"; start_at: [-15.543266666666668,37.77123616632825] | false |
| a5 | arc | center: "p17"; center_at: [-14.3766,36.82842712474619]; end: "p18"; end_at: [-15.543266666666668,37.77123616632825]; radius: 1.5; start: "p19"; start_at: [-12.8766,36.828427124746185] | false |
| l3 | line | P20 → P21 | false |
| a6 | arc | center: "p22"; center_at: [-17.61722,14.98156]; end: "p23"; end_at: [-12.8766,14.981560000000002]; radius: 4.740620000000005; start: "p24"; start_at: [-17.61722,10.240939999999995] | false |
| l4 | line | P25 → P26 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.


### Step 4 — feature 6: Extrude2

Extrude sketch 5 — join, 6.05 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | mid_guide + 0.05 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 5 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d4 | mid_guide + 0.05 mm | 6.05 | mm |

### Step 5 — feature 7: d1_Hub75FrameCouplerMiddle__Middle guide profile 2

Draw sketch on offset; 10 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | (-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d5 | (-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm | -14.55 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 7 — captured geometry](sketches/sketch-7.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc, a5:arc, a6:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-14.55,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-14.55,0.0] |
| P1 | p1 | [-36.82842712474619,-11.74094] | [-36.82842712474619,-14.55,11.74094] |
| P2 | p2 | [-36.82842712474619,-10.240939999999995] | [-36.82842712474619,-14.55,10.240939999999995] |
| P3 | p3 | [-37.77123616632825,-12.907606666666652] | [-37.77123616632825,-14.55,12.907606666666652] |
| P4 | p4 | [-34.0,-8.24094] | [-34.0,-14.55,8.24094] |
| P5 | p5 | [-37.77123616632825,-12.907606666666652] | [-37.77123616632825,-14.55,12.907606666666652] |
| P6 | p6 | [-34.0,-14.240939999999995] | [-34.0,-14.55,14.240939999999995] |
| P7 | p7 | [-34.0,-14.240939999999995] | [-34.0,-14.55,14.240939999999995] |
| P8 | p8 | [-26.8766,-14.240939999999995] | [-26.8766,-14.55,14.240939999999995] |
| P9 | p9 | [-26.8766,-24.240940000000002] | [-26.8766,-14.55,24.240940000000002] |
| P10 | p10 | [-26.8766,-14.240939999999995] | [-26.8766,-14.55,14.240939999999995] |
| P11 | p11 | [-16.8766,-24.240939999999995] | [-16.8766,-14.55,24.240939999999995] |
| P12 | p12 | [-16.8766,-24.240939999999995] | [-16.8766,-14.55,24.240939999999995] |
| P13 | p13 | [-16.8766,-34.0] | [-16.8766,-14.55,34.0] |
| P14 | p14 | [-10.8766,-34.0] | [-10.8766,-14.55,34.0] |
| P15 | p15 | [-16.8766,-34.0] | [-16.8766,-14.55,34.0] |
| P16 | p16 | [-15.543266666666668,-37.771236166328265] | [-15.543266666666668,-14.55,37.771236166328265] |
| P17 | p17 | [-14.3766,-36.82842712474619] | [-14.3766,-14.55,36.82842712474619] |
| P18 | p18 | [-15.543266666666668,-37.771236166328265] | [-15.543266666666668,-14.55,37.771236166328265] |
| P19 | p19 | [-12.8766,-36.828427124746185] | [-12.8766,-14.55,36.828427124746185] |
| P20 | p20 | [-12.8766,-36.828427124746185] | [-12.8766,-14.55,36.828427124746185] |
| P21 | p21 | [-12.8766,-14.981560000000002] | [-12.8766,-14.55,14.981560000000002] |
| P22 | p22 | [-17.61722,-14.98156] | [-17.61722,-14.55,14.98156] |
| P23 | p23 | [-12.8766,-14.981560000000002] | [-12.8766,-14.55,14.981560000000002] |
| P24 | p24 | [-17.61722,-10.240939999999995] | [-17.61722,-14.55,10.240939999999995] |
| P25 | p25 | [-17.61722,-10.240939999999995] | [-17.61722,-14.55,10.240939999999995] |
| P26 | p26 | [-36.82842712474619,-10.240939999999995] | [-36.82842712474619,-14.55,10.240939999999995] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "p1"; center_at: [-36.82842712474619,-11.74094]; end: "p3"; end_at: [-37.77123616632825,-12.907606666666652]; radius: 1.5000000000000053; start: "p2"; start_at: [-36.82842712474619,-10.240939999999995] | false |
| a2 | arc | center: "p4"; center_at: [-34.0,-8.24094]; end: "p6"; end_at: [-34.0,-14.240939999999995]; radius: 5.999999999999987; start: "p5"; start_at: [-37.77123616632825,-12.907606666666652] | false |
| l1 | line | P7 → P8 | false |
| a3 | arc | center: "p9"; center_at: [-26.8766,-24.240940000000002]; end: "p10"; end_at: [-26.8766,-14.240939999999995]; radius: 10.0; start: "p11"; start_at: [-16.8766,-24.240939999999995] | false |
| l2 | line | P12 → P13 | false |
| a4 | arc | center: "p14"; center_at: [-10.8766,-34.0]; end: "p16"; end_at: [-15.543266666666668,-37.771236166328265]; radius: 6.0; start: "p15"; start_at: [-16.8766,-34.0] | false |
| a5 | arc | center: "p17"; center_at: [-14.3766,-36.82842712474619]; end: "p19"; end_at: [-12.8766,-36.828427124746185]; radius: 1.500000000000007; start: "p18"; start_at: [-15.543266666666668,-37.771236166328265] | false |
| l3 | line | P20 → P21 | false |
| a6 | arc | center: "p22"; center_at: [-17.61722,-14.98156]; end: "p24"; end_at: [-17.61722,-10.240939999999995]; radius: 4.74062; start: "p23"; start_at: [-12.8766,-14.981560000000002] | false |
| l4 | line | P25 → P26 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.


### Step 6 — feature 8: Extrude3

Extrude sketch 7 — join, 6.05 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | mid_guide + 0.05 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 7 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d6 | mid_guide + 0.05 mm | 6.05 | mm |

### Step 7 — feature 9: d1_Hub75FrameCouplerMiddle__Middle guide profile 3

Draw sketch on offset; 10 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | (-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d7 | (-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm | -14.55 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 9 — captured geometry](sketches/sketch-9.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc, a5:arc, a6:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-14.55,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-14.55,0.0] |
| P1 | p1 | [36.82842712474619,11.74094] | [36.82842712474619,-14.55,-11.74094] |
| P2 | p2 | [36.82842712474619,10.240939999999995] | [36.82842712474619,-14.55,-10.240939999999995] |
| P3 | p3 | [37.77123616632825,12.907606666666652] | [37.77123616632825,-14.55,-12.907606666666652] |
| P4 | p4 | [34.0,8.24094] | [34.0,-14.55,-8.24094] |
| P5 | p5 | [37.77123616632825,12.907606666666652] | [37.77123616632825,-14.55,-12.907606666666652] |
| P6 | p6 | [34.0,14.240939999999995] | [34.0,-14.55,-14.240939999999995] |
| P7 | p7 | [34.0,14.240939999999995] | [34.0,-14.55,-14.240939999999995] |
| P8 | p8 | [26.8766,14.240939999999995] | [26.8766,-14.55,-14.240939999999995] |
| P9 | p9 | [26.8766,24.240940000000002] | [26.8766,-14.55,-24.240940000000002] |
| P10 | p10 | [26.8766,14.240939999999995] | [26.8766,-14.55,-14.240939999999995] |
| P11 | p11 | [16.8766,24.240939999999995] | [16.8766,-14.55,-24.240939999999995] |
| P12 | p12 | [16.8766,24.240939999999995] | [16.8766,-14.55,-24.240939999999995] |
| P13 | p13 | [16.8766,34.0] | [16.8766,-14.55,-34.0] |
| P14 | p14 | [10.8766,34.0] | [10.8766,-14.55,-34.0] |
| P15 | p15 | [16.8766,34.0] | [16.8766,-14.55,-34.0] |
| P16 | p16 | [15.543266666666668,37.77123616632825] | [15.543266666666668,-14.55,-37.77123616632825] |
| P17 | p17 | [14.3766,36.82842712474619] | [14.3766,-14.55,-36.82842712474619] |
| P18 | p18 | [15.543266666666668,37.77123616632825] | [15.543266666666668,-14.55,-37.77123616632825] |
| P19 | p19 | [12.8766,36.828427124746185] | [12.8766,-14.55,-36.828427124746185] |
| P20 | p20 | [12.8766,36.828427124746185] | [12.8766,-14.55,-36.828427124746185] |
| P21 | p21 | [12.8766,14.981560000000002] | [12.8766,-14.55,-14.981560000000002] |
| P22 | p22 | [17.61722,14.98156] | [17.61722,-14.55,-14.98156] |
| P23 | p23 | [12.8766,14.981560000000002] | [12.8766,-14.55,-14.981560000000002] |
| P24 | p24 | [17.61722,10.240939999999995] | [17.61722,-14.55,-10.240939999999995] |
| P25 | p25 | [17.61722,10.240939999999995] | [17.61722,-14.55,-10.240939999999995] |
| P26 | p26 | [36.82842712474619,10.240939999999995] | [36.82842712474619,-14.55,-10.240939999999995] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "p1"; center_at: [36.82842712474619,11.74094]; end: "p3"; end_at: [37.77123616632825,12.907606666666652]; radius: 1.5000000000000053; start: "p2"; start_at: [36.82842712474619,10.240939999999995] | false |
| a2 | arc | center: "p4"; center_at: [34.0,8.24094]; end: "p6"; end_at: [34.0,14.240939999999995]; radius: 5.999999999999987; start: "p5"; start_at: [37.77123616632825,12.907606666666652] | false |
| l1 | line | P7 → P8 | false |
| a3 | arc | center: "p9"; center_at: [26.8766,24.240940000000002]; end: "p10"; end_at: [26.8766,14.240939999999995]; radius: 10.0; start: "p11"; start_at: [16.8766,24.240939999999995] | false |
| l2 | line | P12 → P13 | false |
| a4 | arc | center: "p14"; center_at: [10.8766,34.0]; end: "p16"; end_at: [15.543266666666668,37.77123616632825]; radius: 6.0; start: "p15"; start_at: [16.8766,34.0] | false |
| a5 | arc | center: "p17"; center_at: [14.3766,36.82842712474619]; end: "p19"; end_at: [12.8766,36.828427124746185]; radius: 1.4999999999999982; start: "p18"; start_at: [15.543266666666668,37.77123616632825] | false |
| l3 | line | P20 → P21 | false |
| a6 | arc | center: "p22"; center_at: [17.61722,14.98156]; end: "p24"; end_at: [17.61722,10.240939999999995]; radius: 4.74062; start: "p23"; start_at: [12.8766,14.981560000000002] | false |
| l4 | line | P25 → P26 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.


### Step 8 — feature 10: Extrude4

Extrude sketch 9 — join, 6.05 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | mid_guide + 0.05 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 9 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d8 | mid_guide + 0.05 mm | 6.05 | mm |

### Step 9 — feature 11: d1_Hub75FrameCouplerMiddle__Middle guide profile 4

Draw sketch on offset; 10 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | (-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d9 | (-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm | -14.55 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 11 — captured geometry](sketches/sketch-11.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc, a5:arc, a6:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-14.55,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-14.55,0.0] |
| P1 | p1 | [36.82842712474619,-11.74094] | [36.82842712474619,-14.55,11.74094] |
| P2 | p2 | [36.82842712474619,-10.240939999999995] | [36.82842712474619,-14.55,10.240939999999995] |
| P3 | p3 | [37.77123616632825,-12.907606666666652] | [37.77123616632825,-14.55,12.907606666666652] |
| P4 | p4 | [34.0,-8.24094] | [34.0,-14.55,8.24094] |
| P5 | p5 | [37.77123616632825,-12.907606666666652] | [37.77123616632825,-14.55,12.907606666666652] |
| P6 | p6 | [34.0,-14.240939999999995] | [34.0,-14.55,14.240939999999995] |
| P7 | p7 | [34.0,-14.240939999999995] | [34.0,-14.55,14.240939999999995] |
| P8 | p8 | [26.8766,-14.240939999999995] | [26.8766,-14.55,14.240939999999995] |
| P9 | p9 | [26.8766,-24.240940000000002] | [26.8766,-14.55,24.240940000000002] |
| P10 | p10 | [26.8766,-14.240939999999995] | [26.8766,-14.55,14.240939999999995] |
| P11 | p11 | [16.8766,-24.240939999999995] | [16.8766,-14.55,24.240939999999995] |
| P12 | p12 | [16.8766,-24.240939999999995] | [16.8766,-14.55,24.240939999999995] |
| P13 | p13 | [16.8766,-34.0] | [16.8766,-14.55,34.0] |
| P14 | p14 | [10.8766,-34.0] | [10.8766,-14.55,34.0] |
| P15 | p15 | [16.8766,-34.0] | [16.8766,-14.55,34.0] |
| P16 | p16 | [15.543266666666668,-37.771236166328265] | [15.543266666666668,-14.55,37.771236166328265] |
| P17 | p17 | [14.3766,-36.82842712474619] | [14.3766,-14.55,36.82842712474619] |
| P18 | p18 | [15.543266666666668,-37.771236166328265] | [15.543266666666668,-14.55,37.771236166328265] |
| P19 | p19 | [12.8766,-36.828427124746185] | [12.8766,-14.55,36.828427124746185] |
| P20 | p20 | [12.8766,-36.828427124746185] | [12.8766,-14.55,36.828427124746185] |
| P21 | p21 | [12.8766,-14.981560000000002] | [12.8766,-14.55,14.981560000000002] |
| P22 | p22 | [17.61722,-14.98156] | [17.61722,-14.55,14.98156] |
| P23 | p23 | [12.8766,-14.981560000000002] | [12.8766,-14.55,14.981560000000002] |
| P24 | p24 | [17.61722,-10.240939999999995] | [17.61722,-14.55,10.240939999999995] |
| P25 | p25 | [17.61722,-10.240939999999995] | [17.61722,-14.55,10.240939999999995] |
| P26 | p26 | [36.82842712474619,-10.240939999999995] | [36.82842712474619,-14.55,10.240939999999995] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "p1"; center_at: [36.82842712474619,-11.74094]; end: "p2"; end_at: [36.82842712474619,-10.240939999999995]; radius: 1.4999999999999858; start: "p3"; start_at: [37.77123616632825,-12.907606666666652] | false |
| a2 | arc | center: "p4"; center_at: [34.0,-8.24094]; end: "p5"; end_at: [37.77123616632825,-12.907606666666652]; radius: 5.999999999999995; start: "p6"; start_at: [34.0,-14.240939999999995] | false |
| l1 | line | P7 → P8 | false |
| a3 | arc | center: "p9"; center_at: [26.8766,-24.240940000000002]; end: "p11"; end_at: [16.8766,-24.240939999999995]; radius: 10.000000000000007; start: "p10"; start_at: [26.8766,-14.240939999999995] | false |
| l2 | line | P12 → P13 | false |
| a4 | arc | center: "p14"; center_at: [10.8766,-34.0]; end: "p15"; end_at: [16.8766,-34.0]; radius: 6.000000000000008; start: "p16"; start_at: [15.543266666666668,-37.771236166328265] | false |
| a5 | arc | center: "p17"; center_at: [14.3766,-36.82842712474619]; end: "p18"; end_at: [15.543266666666668,-37.771236166328265]; radius: 1.5; start: "p19"; start_at: [12.8766,-36.828427124746185] | false |
| l3 | line | P20 → P21 | false |
| a6 | arc | center: "p22"; center_at: [17.61722,-14.98156]; end: "p23"; end_at: [12.8766,-14.981560000000002]; radius: 4.740620000000005; start: "p24"; start_at: [17.61722,-10.240939999999995] | false |
| l4 | line | P25 → P26 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.


### Step 10 — feature 12: Extrude5

Extrude sketch 11 — join, 6.05 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | mid_guide + 0.05 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 11 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d10 | mid_guide + 0.05 mm | 6.05 | mm |

### Step 11 — feature 13: Cylinder1

Cylinder cut — radius 7.45 mm, height 6.1 mm, axis [0.0,1.0,0.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Axis vector | [0.0,1.0,0.0] |
| Base (native XYZ) | ["-(mid_size - (mid_size) + 8 mm)","((-(mid_size - (mid_size) + 14.5 mm)) + (mid_guide / 2)) + (-((mid_guide + 0.1 mm) / 2))","mid_size - (mid_size) + 11 mm"] |
| Component ID | 1 |
| Height expression | mid_guide + 0.1 mm |
| Operation | cut |
| Participating bodies | ["Hub75FrameCouplerMiddle"] |
| Radius expression | (((mid_size - (mid_size) + 7 mm) + (mid_size - (mid_size) + 0.45 mm)) * 2) / 2 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d11 | (((mid_size - (mid_size) + 7 mm) + (mid_size - (mid_size) + 0.45 mm)) * 2) / 2 | 7.45 | mm |
| Height | d12 | mid_guide + 0.1 mm | 6.1 | mm |

### Step 12 — feature 14: Cylinder2

Cylinder cut — radius 7.45 mm, height 6.1 mm, axis [0.0,1.0,0.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Axis vector | [0.0,1.0,0.0] |
| Base (native XYZ) | ["mid_size - (mid_size) + 8 mm","((-(mid_size - (mid_size) + 14.5 mm)) + (mid_guide / 2)) + (-((mid_guide + 0.1 mm) / 2))","-(mid_size - (mid_size) + 11 mm)"] |
| Component ID | 1 |
| Height expression | mid_guide + 0.1 mm |
| Operation | cut |
| Participating bodies | ["Hub75FrameCouplerMiddle"] |
| Radius expression | (((mid_size - (mid_size) + 7 mm) + (mid_size - (mid_size) + 0.45 mm)) * 2) / 2 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d13 | (((mid_size - (mid_size) + 7 mm) + (mid_size - (mid_size) + 0.45 mm)) * 2) / 2 | 7.45 | mm |
| Height | d14 | mid_guide + 0.1 mm | 6.1 | mm |

### Step 13 — feature 15: Cylinder3

Cylinder cut — radius 1.7 mm, height 3.2 mm, axis [0.0,1.0,0.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Axis vector | [0.0,1.0,0.0] |
| Base (native XYZ) | ["-(mid_size - (mid_size) + 8 mm)","(((-(mid_size - (mid_size) + 14.5 mm)) - (mid_base / 2)) + ((mid_base - (mid_base)) / 2)) + (-((mid_base + 0.2 mm) / 2))",0.0] |
| Component ID | 1 |
| Height expression | mid_base + 0.2 mm |
| Operation | cut |
| Participating bodies | ["Hub75FrameCouplerMiddle"] |
| Radius expression | (mid_size - (mid_size) + 3.4 mm) / 2 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d15 | (mid_size - (mid_size) + 3.4 mm) / 2 | 1.7 | mm |
| Height | d16 | mid_base + 0.2 mm | 3.2 | mm |

### Step 14 — feature 16: Cylinder4

Cylinder cut — radius 2.1 mm, height 0.2 mm, axis [0.0,1.0,0.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Axis vector | [0.0,1.0,0.0] |
| Base (native XYZ) | ["-(mid_size - (mid_size) + 8 mm)","(-(mid_size - (mid_size) + 14.5 mm)) - (mid_base) + 0.1 mm + -0.1 mm",0.0] |
| Component ID | 1 |
| Height expression | 0.2 |
| Operation | cut |
| Participating bodies | ["Hub75FrameCouplerMiddle"] |
| Radius expression | (mid_size - (mid_size) + 3.4 mm + 0.8 mm) / 2 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d17 | (mid_size - (mid_size) + 3.4 mm + 0.8 mm) / 2 | 2.1 | mm |
| Height | d18 | 0.2 | 0.2 | mm |

### Step 15 — feature 17: Cylinder5

Cylinder cut — radius 4.7 mm, height 0.9 mm, axis [0.0,1.0,0.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Axis vector | [0.0,1.0,0.0] |
| Base (native XYZ) | ["-(mid_size - (mid_size) + 8 mm)","((-(mid_size - (mid_size) + 14.5 mm)) - ((mid_size - (mid_size) + 0.9 mm) / 2)) + (-((mid_size - (mid_size) + 0.9 mm) / 2))",0.0] |
| Component ID | 1 |
| Height expression | mid_size - (mid_size) + 0.9 mm |
| Operation | cut |
| Participating bodies | ["Hub75FrameCouplerMiddle"] |
| Radius expression | (((mid_size - (mid_size) + 4.25 mm) + (mid_size - (mid_size) + 0.45 mm)) * 2) / 2 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d19 | (((mid_size - (mid_size) + 4.25 mm) + (mid_size - (mid_size) + 0.45 mm)) * 2) / 2 | 4.7 | mm |
| Height | d20 | mid_size - (mid_size) + 0.9 mm | 0.9 | mm |

### Step 16 — feature 18: Cylinder6

Cylinder cut — radius 1.7 mm, height 3.2 mm, axis [0.0,1.0,0.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Axis vector | [0.0,1.0,0.0] |
| Base (native XYZ) | ["mid_size - (mid_size) + 8 mm","(((-(mid_size - (mid_size) + 14.5 mm)) - (mid_base / 2)) + ((mid_base - (mid_base)) / 2)) + (-((mid_base + 0.2 mm) / 2))",0.0] |
| Component ID | 1 |
| Height expression | mid_base + 0.2 mm |
| Operation | cut |
| Participating bodies | ["Hub75FrameCouplerMiddle"] |
| Radius expression | (mid_size - (mid_size) + 3.4 mm) / 2 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d21 | (mid_size - (mid_size) + 3.4 mm) / 2 | 1.7 | mm |
| Height | d22 | mid_base + 0.2 mm | 3.2 | mm |

### Step 17 — feature 19: Cylinder7

Cylinder cut — radius 2.1 mm, height 0.2 mm, axis [0.0,1.0,0.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Axis vector | [0.0,1.0,0.0] |
| Base (native XYZ) | ["mid_size - (mid_size) + 8 mm","(-(mid_size - (mid_size) + 14.5 mm)) - (mid_base) + 0.1 mm + -0.1 mm",0.0] |
| Component ID | 1 |
| Height expression | 0.2 |
| Operation | cut |
| Participating bodies | ["Hub75FrameCouplerMiddle"] |
| Radius expression | (mid_size - (mid_size) + 3.4 mm + 0.8 mm) / 2 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d23 | (mid_size - (mid_size) + 3.4 mm + 0.8 mm) / 2 | 2.1 | mm |
| Height | d24 | 0.2 | 0.2 | mm |

### Step 18 — feature 20: Cylinder8

Cylinder cut — radius 4.7 mm, height 0.9 mm, axis [0.0,1.0,0.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Axis vector | [0.0,1.0,0.0] |
| Base (native XYZ) | ["mid_size - (mid_size) + 8 mm","((-(mid_size - (mid_size) + 14.5 mm)) - ((mid_size - (mid_size) + 0.9 mm) / 2)) + (-((mid_size - (mid_size) + 0.9 mm) / 2))",0.0] |
| Component ID | 1 |
| Height expression | mid_size - (mid_size) + 0.9 mm |
| Operation | cut |
| Participating bodies | ["Hub75FrameCouplerMiddle"] |
| Radius expression | (((mid_size - (mid_size) + 4.25 mm) + (mid_size - (mid_size) + 0.45 mm)) * 2) / 2 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d25 | (((mid_size - (mid_size) + 4.25 mm) + (mid_size - (mid_size) + 0.45 mm)) * 2) / 2 | 4.7 | mm |
| Height | d26 | mid_size - (mid_size) + 0.9 mm | 0.9 | mm |

### Step 19 — feature 21: Cylinder9

Cylinder join — radius 4.7 mm, height 2.4 mm, axis [0.0,1.0,0.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Axis vector | [0.0,1.0,0.0] |
| Base (native XYZ) | ["-(mid_size - (mid_size) + 8 mm)","((-(mid_size - (mid_size) + 14.5 mm)) + ((mid_size - (mid_size) + 2.4 mm) / 2)) + (-((mid_size - (mid_size) + 2.4 mm) / 2))","mid_size - (mid_size) + 11 mm"] |
| Component ID | 1 |
| Height expression | mid_size - (mid_size) + 2.4 mm |
| Operation | join |
| Participating bodies | ["Hub75FrameCouplerMiddle"] |
| Radius expression | ((mid_size - (mid_size) + 4.7 mm) * 2) / 2 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d27 | ((mid_size - (mid_size) + 4.7 mm) * 2) / 2 | 4.7 | mm |
| Height | d28 | mid_size - (mid_size) + 2.4 mm | 2.4 | mm |

Native warning: the joined piece doesn't touch `Hub75FrameCouplerMiddle`, so `Hub75FrameCouplerMiddle` is now in 2 separate pieces (New Body makes it a body of its own)

### Step 20 — feature 22: Cylinder10

Cylinder join — radius 1.05 mm, height 2 mm, axis [0.0,1.0,0.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Axis vector | [0.0,1.0,0.0] |
| Base (native XYZ) | ["-(mid_size - (mid_size) + 8 mm)","(((-(mid_size - (mid_size) + 14.5 mm)) + (mid_size - (mid_size) + 2.4 mm)) + ((mid_size - (mid_size) + 2 mm) / 2)) + (-((mid_size - (mid_size) + 2 mm) / 2))","mid_size - (mid_size) + 11 mm"] |
| Component ID | 1 |
| Height expression | mid_size - (mid_size) + 2 mm |
| Operation | join |
| Participating bodies | ["Hub75FrameCouplerMiddle"] |
| Radius expression | ((mid_size - (mid_size) + 1.05 mm) * 2) / 2 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d29 | ((mid_size - (mid_size) + 1.05 mm) * 2) / 2 | 1.05 | mm |
| Height | d30 | mid_size - (mid_size) + 2 mm | 2.0 | mm |

### Step 21 — feature 23: Cylinder11

Cylinder join — radius 4.7 mm, height 2.4 mm, axis [0.0,1.0,0.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Axis vector | [0.0,1.0,0.0] |
| Base (native XYZ) | ["mid_size - (mid_size) + 8 mm","((-(mid_size - (mid_size) + 14.5 mm)) + ((mid_size - (mid_size) + 2.4 mm) / 2)) + (-((mid_size - (mid_size) + 2.4 mm) / 2))","-(mid_size - (mid_size) + 11 mm)"] |
| Component ID | 1 |
| Height expression | mid_size - (mid_size) + 2.4 mm |
| Operation | join |
| Participating bodies | ["Hub75FrameCouplerMiddle"] |
| Radius expression | ((mid_size - (mid_size) + 4.7 mm) * 2) / 2 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d31 | ((mid_size - (mid_size) + 4.7 mm) * 2) / 2 | 4.7 | mm |
| Height | d32 | mid_size - (mid_size) + 2.4 mm | 2.4 | mm |

Native warning: the joined piece doesn't touch `Hub75FrameCouplerMiddle`, so `Hub75FrameCouplerMiddle` is now in 3 separate pieces (New Body makes it a body of its own)

### Step 22 — feature 24: Cylinder12

Cylinder join — radius 1.05 mm, height 2 mm, axis [0.0,1.0,0.0].

State: **active**.

| Property | Captured value |
| --- | --- |
| Axis vector | [0.0,1.0,0.0] |
| Base (native XYZ) | ["mid_size - (mid_size) + 8 mm","(((-(mid_size - (mid_size) + 14.5 mm)) + (mid_size - (mid_size) + 2.4 mm)) + ((mid_size - (mid_size) + 2 mm) / 2)) + (-((mid_size - (mid_size) + 2 mm) / 2))","-(mid_size - (mid_size) + 11 mm)"] |
| Component ID | 1 |
| Height expression | mid_size - (mid_size) + 2 mm |
| Operation | join |
| Participating bodies | ["Hub75FrameCouplerMiddle"] |
| Radius expression | ((mid_size - (mid_size) + 1.05 mm) * 2) / 2 |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Radius | d33 | ((mid_size - (mid_size) + 1.05 mm) * 2) / 2 | 1.05 | mm |
| Height | d34 | mid_size - (mid_size) + 2 mm | 2.0 | mm |

### Step 23 — feature 25: d1_Hub75FrameCouplerMiddle__middle seam guide slice 1

Draw sketch on offset; 8 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 0) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d35 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 0) | -14.55 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 25 — captured geometry](sketches/sketch-25.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-14.55,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-14.55,0.0] |
| P1 | p1 | [-1.125,-39.01625] | [-1.125,-14.55,39.01625] |
| P2 | p2 | [-0.14124999999999993,-40.0] | [-0.14124999999999993,-14.55,40.0] |
| P3 | p3 | [-0.8368665112499999,-39.71186651125001] | [-0.8368665112499999,-14.55,39.71186651125001] |
| P4 | a1.center | [-0.14125073493522544,-39.01625073493523] | [-0.14125073493522544,-14.55,39.01625073493523] |
| P5 | p4 | [-0.14124999999999993,-40.0] | [-0.14124999999999993,-14.55,40.0] |
| P6 | p5 | [0.14124999999999993,-40.0] | [0.14124999999999993,-14.55,40.0] |
| P7 | p6 | [0.14124999999999993,-40.0] | [0.14124999999999993,-14.55,40.0] |
| P8 | p7 | [1.125,-39.01625] | [1.125,-14.55,39.01625] |
| P9 | p8 | [0.8368665112499999,-39.71186651125001] | [0.8368665112499999,-14.55,39.71186651125001] |
| P10 | a2.center | [0.14125073493522544,-39.01625073493523] | [0.14125073493522544,-14.55,39.01625073493523] |
| P11 | p9 | [1.125,-39.01625] | [1.125,-14.55,39.01625] |
| P12 | p10 | [1.125,39.01625] | [1.125,-14.55,-39.01625] |
| P13 | p11 | [1.125,39.01625] | [1.125,-14.55,-39.01625] |
| P14 | p12 | [0.14124999999999993,40.0] | [0.14124999999999993,-14.55,-40.0] |
| P15 | p13 | [0.8368665112499999,39.71186651125001] | [0.8368665112499999,-14.55,-39.71186651125001] |
| P16 | a3.center | [0.14125073493522544,39.01625073493523] | [0.14125073493522544,-14.55,-39.01625073493523] |
| P17 | p14 | [0.14124999999999993,40.0] | [0.14124999999999993,-14.55,-40.0] |
| P18 | p15 | [-0.14124999999999993,40.0] | [-0.14124999999999993,-14.55,-40.0] |
| P19 | p16 | [-0.14124999999999993,40.0] | [-0.14124999999999993,-14.55,-40.0] |
| P20 | p17 | [-1.125,39.01625] | [-1.125,-14.55,-39.01625] |
| P21 | p18 | [-0.8368665112499999,39.71186651125001] | [-0.8368665112499999,-14.55,-39.71186651125001] |
| P22 | a4.center | [-0.14125073493522544,39.01625073493523] | [-0.14125073493522544,-14.55,-39.01625073493523] |
| P23 | p19 | [-1.125,39.01625] | [-1.125,-14.55,-39.01625] |
| P24 | p20 | [-1.125,-39.01625] | [-1.125,-14.55,39.01625] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "a1.center"; center_at: [-0.14125073493522544,-39.01625073493523]; end: "p2"; end_at: [-0.14124999999999993,-40.0]; radius: 0.9837492650650491; start: "p1"; start_at: [-1.125,-39.01625] | false |
| l1 | line | P5 → P6 | false |
| a2 | arc | center: "a2.center"; center_at: [0.14125073493522544,-39.01625073493523]; end: "p7"; end_at: [1.125,-39.01625]; radius: 0.9837492650650478; start: "p6"; start_at: [0.14124999999999993,-40.0] | false |
| l2 | line | P11 → P12 | false |
| a3 | arc | center: "a3.center"; center_at: [0.14125073493522544,39.01625073493523]; end: "p12"; end_at: [0.14124999999999993,40.0]; radius: 0.9837492650650491; start: "p11"; start_at: [1.125,39.01625] | false |
| l3 | line | P17 → P18 | false |
| a4 | arc | center: "a4.center"; center_at: [-0.14125073493522544,39.01625073493523]; end: "p17"; end_at: [-1.125,39.01625]; radius: 0.9837492650650478; start: "p16"; start_at: [-0.14124999999999993,40.0] | false |
| l4 | line | P23 → P24 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| point_on_curve | {"c":0,"id":"k1","name":"Coincident","p":3} |
| point_on_curve | {"c":2,"id":"k2","name":"Coincident","p":9} |
| point_on_curve | {"c":4,"id":"k3","name":"Coincident","p":15} |
| point_on_curve | {"c":6,"id":"k4","name":"Coincident","p":21} |


### Step 24 — feature 26: Extrude6

Extrude sketch 25 — join, 0.263125 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 25 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d36 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm |

### Step 25 — feature 27: d1_Hub75FrameCouplerMiddle__middle seam guide slice 2

Draw sketch on offset; 8 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 1) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d37 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 1) | -14.296875 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 27 — captured geometry](sketches/sketch-27.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-14.296875,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-14.296875,0.0] |
| P1 | p1 | [-1.0999999999999999,-39.0325] | [-1.0999999999999999,-14.296875,39.0325] |
| P2 | p2 | [-0.13249999999999992,-40.0] | [-0.13249999999999992,-14.296875,40.0] |
| P3 | p3 | [-0.8166260224999998,-39.71662602250001] | [-0.8166260224999998,-14.296875,39.71662602250001] |
| P4 | a1.center | [-0.1325007227952545,-39.032500722795255] | [-0.1325007227952545,-14.296875,39.032500722795255] |
| P5 | p4 | [-0.13249999999999992,-40.0] | [-0.13249999999999992,-14.296875,40.0] |
| P6 | p5 | [0.13249999999999992,-40.0] | [0.13249999999999992,-14.296875,40.0] |
| P7 | p6 | [0.13249999999999992,-40.0] | [0.13249999999999992,-14.296875,40.0] |
| P8 | p7 | [1.0999999999999999,-39.0325] | [1.0999999999999999,-14.296875,39.0325] |
| P9 | p8 | [0.8166260224999998,-39.71662602250001] | [0.8166260224999998,-14.296875,39.71662602250001] |
| P10 | a2.center | [0.13250072279525454,-39.032500722795255] | [0.13250072279525454,-14.296875,39.032500722795255] |
| P11 | p9 | [1.0999999999999999,-39.0325] | [1.0999999999999999,-14.296875,39.0325] |
| P12 | p10 | [1.0999999999999999,39.0325] | [1.0999999999999999,-14.296875,-39.0325] |
| P13 | p11 | [1.0999999999999999,39.0325] | [1.0999999999999999,-14.296875,-39.0325] |
| P14 | p12 | [0.13249999999999992,40.0] | [0.13249999999999992,-14.296875,-40.0] |
| P15 | p13 | [0.8166260224999998,39.71662602250001] | [0.8166260224999998,-14.296875,-39.71662602250001] |
| P16 | a3.center | [0.1325007227952545,39.032500722795255] | [0.1325007227952545,-14.296875,-39.032500722795255] |
| P17 | p14 | [0.13249999999999992,40.0] | [0.13249999999999992,-14.296875,-40.0] |
| P18 | p15 | [-0.13249999999999992,40.0] | [-0.13249999999999992,-14.296875,-40.0] |
| P19 | p16 | [-0.13249999999999992,40.0] | [-0.13249999999999992,-14.296875,-40.0] |
| P20 | p17 | [-1.0999999999999999,39.0325] | [-1.0999999999999999,-14.296875,-39.0325] |
| P21 | p18 | [-0.8166260224999998,39.71662602250001] | [-0.8166260224999998,-14.296875,-39.71662602250001] |
| P22 | a4.center | [-0.13250072279525454,39.032500722795255] | [-0.13250072279525454,-14.296875,-39.032500722795255] |
| P23 | p19 | [-1.0999999999999999,39.0325] | [-1.0999999999999999,-14.296875,-39.0325] |
| P24 | p20 | [-1.0999999999999999,-39.0325] | [-1.0999999999999999,-14.296875,39.0325] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "a1.center"; center_at: [-0.1325007227952545,-39.032500722795255]; end: "p2"; end_at: [-0.13249999999999992,-40.0]; radius: 0.9674992772050154; start: "p1"; start_at: [-1.0999999999999999,-39.0325] | false |
| l1 | line | P5 → P6 | false |
| a2 | arc | center: "a2.center"; center_at: [0.13250072279525454,-39.032500722795255]; end: "p7"; end_at: [1.0999999999999999,-39.0325]; radius: 0.9674992772050146; start: "p6"; start_at: [0.13249999999999992,-40.0] | false |
| l2 | line | P11 → P12 | false |
| a3 | arc | center: "a3.center"; center_at: [0.1325007227952545,39.032500722795255]; end: "p12"; end_at: [0.13249999999999992,40.0]; radius: 0.9674992772050154; start: "p11"; start_at: [1.0999999999999999,39.0325] | false |
| l3 | line | P17 → P18 | false |
| a4 | arc | center: "a4.center"; center_at: [-0.13250072279525454,39.032500722795255]; end: "p17"; end_at: [-1.0999999999999999,39.0325]; radius: 0.9674992772050146; start: "p16"; start_at: [-0.13249999999999992,40.0] | false |
| l4 | line | P23 → P24 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| point_on_curve | {"c":0,"id":"k1","name":"Coincident","p":3} |
| point_on_curve | {"c":2,"id":"k2","name":"Coincident","p":9} |
| point_on_curve | {"c":4,"id":"k3","name":"Coincident","p":15} |
| point_on_curve | {"c":6,"id":"k4","name":"Coincident","p":21} |


### Step 26 — feature 28: Extrude7

Extrude sketch 27 — join, 0.263125 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 27 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d38 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm |

### Step 27 — feature 29: d1_Hub75FrameCouplerMiddle__middle seam guide slice 3

Draw sketch on offset; 8 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 2) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d39 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 2) | -14.04375 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 29 — captured geometry](sketches/sketch-29.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-14.043750000000001,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-14.043750000000001,0.0] |
| P1 | p1 | [-1.075,-39.04875] | [-1.075,-14.043750000000001,39.04875] |
| P2 | p2 | [-0.12374999999999993,-40.0] | [-0.12374999999999993,-14.043750000000001,40.0] |
| P3 | p3 | [-0.7963855337499999,-39.72138553375001] | [-0.7963855337499999,-14.043750000000001,39.72138553375001] |
| P4 | a1.center | [-0.12375071065528381,-39.048750710655284] | [-0.12375071065528381,-14.043750000000001,39.048750710655284] |
| P5 | p4 | [-0.12374999999999993,-40.0] | [-0.12374999999999993,-14.043750000000001,40.0] |
| P6 | p5 | [0.12374999999999993,-40.0] | [0.12374999999999993,-14.043750000000001,40.0] |
| P7 | p6 | [0.12374999999999993,-40.0] | [0.12374999999999993,-14.043750000000001,40.0] |
| P8 | p7 | [1.075,-39.04875] | [1.075,-14.043750000000001,39.04875] |
| P9 | p8 | [0.7963855337499999,-39.72138553375001] | [0.7963855337499999,-14.043750000000001,39.72138553375001] |
| P10 | a2.center | [0.12375071065528376,-39.048750710655284] | [0.12375071065528376,-14.043750000000001,39.048750710655284] |
| P11 | p9 | [1.075,-39.04875] | [1.075,-14.043750000000001,39.04875] |
| P12 | p10 | [1.075,39.04875] | [1.075,-14.043750000000001,-39.04875] |
| P13 | p11 | [1.075,39.04875] | [1.075,-14.043750000000001,-39.04875] |
| P14 | p12 | [0.12374999999999993,40.0] | [0.12374999999999993,-14.043750000000001,-40.0] |
| P15 | p13 | [0.7963855337499999,39.72138553375001] | [0.7963855337499999,-14.043750000000001,-39.72138553375001] |
| P16 | a3.center | [0.12375071065528381,39.048750710655284] | [0.12375071065528381,-14.043750000000001,-39.048750710655284] |
| P17 | p14 | [0.12374999999999993,40.0] | [0.12374999999999993,-14.043750000000001,-40.0] |
| P18 | p15 | [-0.12374999999999993,40.0] | [-0.12374999999999993,-14.043750000000001,-40.0] |
| P19 | p16 | [-0.12374999999999993,40.0] | [-0.12374999999999993,-14.043750000000001,-40.0] |
| P20 | p17 | [-1.075,39.04875] | [-1.075,-14.043750000000001,-39.04875] |
| P21 | p18 | [-0.7963855337499999,39.72138553375001] | [-0.7963855337499999,-14.043750000000001,-39.72138553375001] |
| P22 | a4.center | [-0.12375071065528376,39.048750710655284] | [-0.12375071065528376,-14.043750000000001,-39.048750710655284] |
| P23 | p19 | [-1.075,39.04875] | [-1.075,-14.043750000000001,-39.04875] |
| P24 | p20 | [-1.075,-39.04875] | [-1.075,-14.043750000000001,39.04875] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "a1.center"; center_at: [-0.12375071065528381,-39.048750710655284]; end: "p2"; end_at: [-0.12374999999999993,-40.0]; radius: 0.9512492893449817; start: "p1"; start_at: [-1.075,-39.04875] | false |
| l1 | line | P5 → P6 | false |
| a2 | arc | center: "a2.center"; center_at: [0.12375071065528376,-39.048750710655284]; end: "p7"; end_at: [1.075,-39.04875]; radius: 0.9512492893449814; start: "p6"; start_at: [0.12374999999999993,-40.0] | false |
| l2 | line | P11 → P12 | false |
| a3 | arc | center: "a3.center"; center_at: [0.12375071065528381,39.048750710655284]; end: "p12"; end_at: [0.12374999999999993,40.0]; radius: 0.9512492893449817; start: "p11"; start_at: [1.075,39.04875] | false |
| l3 | line | P17 → P18 | false |
| a4 | arc | center: "a4.center"; center_at: [-0.12375071065528376,39.048750710655284]; end: "p17"; end_at: [-1.075,39.04875]; radius: 0.9512492893449814; start: "p16"; start_at: [-0.12374999999999993,40.0] | false |
| l4 | line | P23 → P24 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| point_on_curve | {"c":0,"id":"k1","name":"Coincident","p":3} |
| point_on_curve | {"c":2,"id":"k2","name":"Coincident","p":9} |
| point_on_curve | {"c":4,"id":"k3","name":"Coincident","p":15} |
| point_on_curve | {"c":6,"id":"k4","name":"Coincident","p":21} |


### Step 28 — feature 30: Extrude8

Extrude sketch 29 — join, 0.263125 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 29 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d40 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm |

### Step 29 — feature 31: d1_Hub75FrameCouplerMiddle__middle seam guide slice 4

Draw sketch on offset; 8 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 3) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d41 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 3) | -13.790625 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 31 — captured geometry](sketches/sketch-31.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-13.790625,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-13.790625,0.0] |
| P1 | p1 | [-1.0499999999999998,-39.065] | [-1.0499999999999998,-13.790625,39.065] |
| P2 | p2 | [-0.11499999999999994,-40.0] | [-0.11499999999999994,-13.790625,40.0] |
| P3 | p3 | [-0.7761450449999998,-39.72614504500001] | [-0.7761450449999998,-13.790625,39.72614504500001] |
| P4 | a1.center | [-0.11500069851531286,-39.06500069851531] | [-0.11500069851531286,-13.790625,39.06500069851531] |
| P5 | p4 | [-0.11499999999999994,-40.0] | [-0.11499999999999994,-13.790625,40.0] |
| P6 | p5 | [0.11499999999999994,-40.0] | [0.11499999999999994,-13.790625,40.0] |
| P7 | p6 | [0.11499999999999994,-40.0] | [0.11499999999999994,-13.790625,40.0] |
| P8 | p7 | [1.0499999999999998,-39.065] | [1.0499999999999998,-13.790625,39.065] |
| P9 | p8 | [0.7761450449999998,-39.72614504500001] | [0.7761450449999998,-13.790625,39.72614504500001] |
| P10 | a2.center | [0.11500069851531292,-39.06500069851531] | [0.11500069851531292,-13.790625,39.06500069851531] |
| P11 | p9 | [1.0499999999999998,-39.065] | [1.0499999999999998,-13.790625,39.065] |
| P12 | p10 | [1.0499999999999998,39.065] | [1.0499999999999998,-13.790625,-39.065] |
| P13 | p11 | [1.0499999999999998,39.065] | [1.0499999999999998,-13.790625,-39.065] |
| P14 | p12 | [0.11499999999999994,40.0] | [0.11499999999999994,-13.790625,-40.0] |
| P15 | p13 | [0.7761450449999998,39.72614504500001] | [0.7761450449999998,-13.790625,-39.72614504500001] |
| P16 | a3.center | [0.11500069851531286,39.06500069851531] | [0.11500069851531286,-13.790625,-39.06500069851531] |
| P17 | p14 | [0.11499999999999994,40.0] | [0.11499999999999994,-13.790625,-40.0] |
| P18 | p15 | [-0.11499999999999994,40.0] | [-0.11499999999999994,-13.790625,-40.0] |
| P19 | p16 | [-0.11499999999999994,40.0] | [-0.11499999999999994,-13.790625,-40.0] |
| P20 | p17 | [-1.0499999999999998,39.065] | [-1.0499999999999998,-13.790625,-39.065] |
| P21 | p18 | [-0.7761450449999998,39.72614504500001] | [-0.7761450449999998,-13.790625,-39.72614504500001] |
| P22 | a4.center | [-0.11500069851531292,39.06500069851531] | [-0.11500069851531292,-13.790625,-39.06500069851531] |
| P23 | p19 | [-1.0499999999999998,39.065] | [-1.0499999999999998,-13.790625,-39.065] |
| P24 | p20 | [-1.0499999999999998,-39.065] | [-1.0499999999999998,-13.790625,39.065] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "a1.center"; center_at: [-0.11500069851531286,-39.06500069851531]; end: "p2"; end_at: [-0.11499999999999994,-40.0]; radius: 0.9349993014849478; start: "p1"; start_at: [-1.0499999999999998,-39.065] | false |
| l1 | line | P5 → P6 | false |
| a2 | arc | center: "a2.center"; center_at: [0.11500069851531292,-39.06500069851531]; end: "p7"; end_at: [1.0499999999999998,-39.065]; radius: 0.9349993014849483; start: "p6"; start_at: [0.11499999999999994,-40.0] | false |
| l2 | line | P11 → P12 | false |
| a3 | arc | center: "a3.center"; center_at: [0.11500069851531286,39.06500069851531]; end: "p12"; end_at: [0.11499999999999994,40.0]; radius: 0.9349993014849478; start: "p11"; start_at: [1.0499999999999998,39.065] | false |
| l3 | line | P17 → P18 | false |
| a4 | arc | center: "a4.center"; center_at: [-0.11500069851531292,39.06500069851531]; end: "p17"; end_at: [-1.0499999999999998,39.065]; radius: 0.9349993014849483; start: "p16"; start_at: [-0.11499999999999994,40.0] | false |
| l4 | line | P23 → P24 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| point_on_curve | {"c":0,"id":"k1","name":"Coincident","p":3} |
| point_on_curve | {"c":2,"id":"k2","name":"Coincident","p":9} |
| point_on_curve | {"c":4,"id":"k3","name":"Coincident","p":15} |
| point_on_curve | {"c":6,"id":"k4","name":"Coincident","p":21} |


### Step 30 — feature 32: Extrude9

Extrude sketch 31 — join, 0.263125 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 31 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d42 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm |

### Step 31 — feature 33: d1_Hub75FrameCouplerMiddle__middle seam guide slice 5

Draw sketch on offset; 8 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 4) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d43 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 4) | -13.5375 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 33 — captured geometry](sketches/sketch-33.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-13.537500000000001,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-13.537500000000001,0.0] |
| P1 | p1 | [-1.025,-39.08125] | [-1.025,-13.537500000000001,39.08125] |
| P2 | p2 | [-0.10624999999999994,-40.0] | [-0.10624999999999994,-13.537500000000001,40.0] |
| P3 | p3 | [-0.7559045562499999,-39.73090455625001] | [-0.7559045562499999,-13.537500000000001,39.73090455625001] |
| P4 | a1.center | [-0.10625068637534196,-39.08125068637534] | [-0.10625068637534196,-13.537500000000001,39.08125068637534] |
| P5 | p4 | [-0.10624999999999994,-40.0] | [-0.10624999999999994,-13.537500000000001,40.0] |
| P6 | p5 | [0.10624999999999994,-40.0] | [0.10624999999999994,-13.537500000000001,40.0] |
| P7 | p6 | [0.10624999999999994,-40.0] | [0.10624999999999994,-13.537500000000001,40.0] |
| P8 | p7 | [1.025,-39.08125] | [1.025,-13.537500000000001,39.08125] |
| P9 | p8 | [0.7559045562499999,-39.73090455625001] | [0.7559045562499999,-13.537500000000001,39.73090455625001] |
| P10 | a2.center | [0.10625068637534207,-39.08125068637534] | [0.10625068637534207,-13.537500000000001,39.08125068637534] |
| P11 | p9 | [1.025,-39.08125] | [1.025,-13.537500000000001,39.08125] |
| P12 | p10 | [1.025,39.08125] | [1.025,-13.537500000000001,-39.08125] |
| P13 | p11 | [1.025,39.08125] | [1.025,-13.537500000000001,-39.08125] |
| P14 | p12 | [0.10624999999999994,40.0] | [0.10624999999999994,-13.537500000000001,-40.0] |
| P15 | p13 | [0.7559045562499999,39.73090455625] | [0.7559045562499999,-13.537500000000001,-39.73090455625] |
| P16 | a3.center | [0.10625068637532387,39.08125068637533] | [0.10625068637532387,-13.537500000000001,-39.08125068637533] |
| P17 | p14 | [0.10624999999999994,40.0] | [0.10624999999999994,-13.537500000000001,-40.0] |
| P18 | p15 | [-0.10624999999999994,40.0] | [-0.10624999999999994,-13.537500000000001,-40.0] |
| P19 | p16 | [-0.10624999999999994,40.0] | [-0.10624999999999994,-13.537500000000001,-40.0] |
| P20 | p17 | [-1.025,39.08125] | [-1.025,-13.537500000000001,-39.08125] |
| P21 | p18 | [-0.7559045562499999,39.73090455625] | [-0.7559045562499999,-13.537500000000001,-39.73090455625] |
| P22 | a4.center | [-0.10625068637532742,39.08125068637533] | [-0.10625068637532742,-13.537500000000001,-39.08125068637533] |
| P23 | p19 | [-1.025,39.08125] | [-1.025,-13.537500000000001,-39.08125] |
| P24 | p20 | [-1.025,-39.08125] | [-1.025,-13.537500000000001,39.08125] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "a1.center"; center_at: [-0.10625068637534196,-39.08125068637534]; end: "p2"; end_at: [-0.10624999999999994,-40.0]; radius: 0.9187493136249143; start: "p1"; start_at: [-1.025,-39.08125] | false |
| l1 | line | P5 → P6 | false |
| a2 | arc | center: "a2.center"; center_at: [0.10625068637534207,-39.08125068637534]; end: "p7"; end_at: [1.025,-39.08125]; radius: 0.9187493136249151; start: "p6"; start_at: [0.10624999999999994,-40.0] | false |
| l2 | line | P11 → P12 | false |
| a3 | arc | center: "a3.center"; center_at: [0.10625068637532387,39.08125068637533]; end: "p12"; end_at: [0.10624999999999994,40.0]; radius: 0.9187493136249324; start: "p11"; start_at: [1.025,39.08125] | false |
| l3 | line | P17 → P18 | false |
| a4 | arc | center: "a4.center"; center_at: [-0.10625068637532742,39.08125068637533]; end: "p17"; end_at: [-1.025,39.08125]; radius: 0.9187493136249293; start: "p16"; start_at: [-0.10624999999999994,40.0] | false |
| l4 | line | P23 → P24 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| point_on_curve | {"c":0,"id":"k1","name":"Coincident","p":3} |
| point_on_curve | {"c":2,"id":"k2","name":"Coincident","p":9} |
| point_on_curve | {"c":4,"id":"k3","name":"Coincident","p":15} |
| point_on_curve | {"c":6,"id":"k4","name":"Coincident","p":21} |


### Step 32 — feature 34: Extrude10

Extrude sketch 33 — join, 0.263125 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 33 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d44 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm |

### Step 33 — feature 35: d1_Hub75FrameCouplerMiddle__middle seam guide slice 6

Draw sketch on offset; 8 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 5) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d45 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 5) | -13.284375 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 35 — captured geometry](sketches/sketch-35.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-13.284375,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-13.284375,0.0] |
| P1 | p1 | [-0.9999999999999999,-39.0975] | [-0.9999999999999999,-13.284375,39.0975] |
| P2 | p2 | [-0.09749999999999995,-40.0] | [-0.09749999999999995,-13.284375,40.0] |
| P3 | p3 | [-0.7356640674999999,-39.73566406750001] | [-0.7356640674999999,-13.284375,39.73566406750001] |
| P4 | a1.center | [-0.09750067423537151,-39.09750067423537] | [-0.09750067423537151,-13.284375,39.09750067423537] |
| P5 | p4 | [-0.09749999999999995,-40.0] | [-0.09749999999999995,-13.284375,40.0] |
| P6 | p5 | [0.09749999999999995,-40.0] | [0.09749999999999995,-13.284375,40.0] |
| P7 | p6 | [0.09749999999999995,-40.0] | [0.09749999999999995,-13.284375,40.0] |
| P8 | p7 | [0.9999999999999999,-39.0975] | [0.9999999999999999,-13.284375,39.0975] |
| P9 | p8 | [0.7356640674999999,-39.73566406750001] | [0.7356640674999999,-13.284375,39.73566406750001] |
| P10 | a2.center | [0.09750067423537123,-39.09750067423537] | [0.09750067423537123,-13.284375,39.09750067423537] |
| P11 | p9 | [0.9999999999999999,-39.0975] | [0.9999999999999999,-13.284375,39.0975] |
| P12 | p10 | [0.9999999999999999,39.0975] | [0.9999999999999999,-13.284375,-39.0975] |
| P13 | p11 | [0.9999999999999999,39.0975] | [0.9999999999999999,-13.284375,-39.0975] |
| P14 | p12 | [0.09749999999999995,40.0] | [0.09749999999999995,-13.284375,-40.0] |
| P15 | p13 | [0.7356640674999999,39.735664067500004] | [0.7356640674999999,-13.284375,-39.735664067500004] |
| P16 | a3.center | [0.09750067423536546,39.09750067423536] | [0.09750067423536546,-13.284375,-39.09750067423536] |
| P17 | p14 | [0.09749999999999995,40.0] | [0.09749999999999995,-13.284375,-40.0] |
| P18 | p15 | [-0.09749999999999995,40.0] | [-0.09749999999999995,-13.284375,-40.0] |
| P19 | p16 | [-0.09749999999999995,40.0] | [-0.09749999999999995,-13.284375,-40.0] |
| P20 | p17 | [-0.9999999999999999,39.0975] | [-0.9999999999999999,-13.284375,-39.0975] |
| P21 | p18 | [-0.7356640674999999,39.735664067500004] | [-0.7356640674999999,-13.284375,-39.735664067500004] |
| P22 | a4.center | [-0.09750067423535674,39.097500674235356] | [-0.09750067423535674,-13.284375,-39.097500674235356] |
| P23 | p19 | [-0.9999999999999999,39.0975] | [-0.9999999999999999,-13.284375,-39.0975] |
| P24 | p20 | [-0.9999999999999999,-39.0975] | [-0.9999999999999999,-13.284375,39.0975] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "a1.center"; center_at: [-0.09750067423537151,-39.09750067423537]; end: "p2"; end_at: [-0.09749999999999995,-40.0]; radius: 0.9024993257648801; start: "p1"; start_at: [-0.9999999999999999,-39.0975] | false |
| l1 | line | P5 → P6 | false |
| a2 | arc | center: "a2.center"; center_at: [0.09750067423537123,-39.09750067423537]; end: "p7"; end_at: [0.9999999999999999,-39.0975]; radius: 0.9024993257648819; start: "p6"; start_at: [0.09749999999999995,-40.0] | false |
| l2 | line | P11 → P12 | false |
| a3 | arc | center: "a3.center"; center_at: [0.09750067423536546,39.09750067423536]; end: "p12"; end_at: [0.09749999999999995,40.0]; radius: 0.9024993257648862; start: "p11"; start_at: [0.9999999999999999,39.0975] | false |
| l3 | line | P17 → P18 | false |
| a4 | arc | center: "a4.center"; center_at: [-0.09750067423535674,39.097500674235356]; end: "p17"; end_at: [-0.9999999999999999,39.0975]; radius: 0.9024993257648961; start: "p16"; start_at: [-0.09749999999999995,40.0] | false |
| l4 | line | P23 → P24 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| point_on_curve | {"c":0,"id":"k1","name":"Coincident","p":3} |
| point_on_curve | {"c":2,"id":"k2","name":"Coincident","p":9} |
| point_on_curve | {"c":4,"id":"k3","name":"Coincident","p":15} |
| point_on_curve | {"c":6,"id":"k4","name":"Coincident","p":21} |


### Step 34 — feature 36: Extrude11

Extrude sketch 35 — join, 0.263125 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 35 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d46 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm |

### Step 35 — feature 37: d1_Hub75FrameCouplerMiddle__middle seam guide slice 7

Draw sketch on offset; 8 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 6) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d47 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 6) | -13.03125 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 37 — captured geometry](sketches/sketch-37.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-13.03125,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-13.03125,0.0] |
| P1 | p1 | [-0.9749999999999999,-39.113749999999996] | [-0.9749999999999999,-13.03125,39.113749999999996] |
| P2 | p2 | [-0.08874999999999995,-40.0] | [-0.08874999999999995,-13.03125,40.0] |
| P3 | p3 | [-0.7154235787499998,-39.74042357875001] | [-0.7154235787499998,-13.03125,39.74042357875001] |
| P4 | a1.center | [-0.08875066209540022,-39.1137506620954] | [-0.08875066209540022,-13.03125,39.1137506620954] |
| P5 | p4 | [-0.08874999999999995,-40.0] | [-0.08874999999999995,-13.03125,40.0] |
| P6 | p5 | [0.08874999999999995,-40.0] | [0.08874999999999995,-13.03125,40.0] |
| P7 | p6 | [0.08874999999999995,-40.0] | [0.08874999999999995,-13.03125,40.0] |
| P8 | p7 | [0.9749999999999999,-39.113749999999996] | [0.9749999999999999,-13.03125,39.113749999999996] |
| P9 | p8 | [0.7154235787499998,-39.74042357875001] | [0.7154235787499998,-13.03125,39.74042357875001] |
| P10 | a2.center | [0.0887506620954005,-39.1137506620954] | [0.0887506620954005,-13.03125,39.1137506620954] |
| P11 | p9 | [0.9749999999999999,-39.113749999999996] | [0.9749999999999999,-13.03125,39.113749999999996] |
| P12 | p10 | [0.9749999999999999,39.113749999999996] | [0.9749999999999999,-13.03125,-39.113749999999996] |
| P13 | p11 | [0.9749999999999999,39.113749999999996] | [0.9749999999999999,-13.03125,-39.113749999999996] |
| P14 | p12 | [0.08874999999999995,40.0] | [0.08874999999999995,-13.03125,-40.0] |
| P15 | p13 | [0.7154235787499998,39.740423578750004] | [0.7154235787499998,-13.03125,-39.740423578750004] |
| P16 | a3.center | [0.08875066209538202,39.113750662095384] | [0.08875066209538202,-13.03125,-39.113750662095384] |
| P17 | p14 | [0.08874999999999995,40.0] | [0.08874999999999995,-13.03125,-40.0] |
| P18 | p15 | [-0.08874999999999995,40.0] | [-0.08874999999999995,-13.03125,-40.0] |
| P19 | p16 | [-0.08874999999999995,40.0] | [-0.08874999999999995,-13.03125,-40.0] |
| P20 | p17 | [-0.9749999999999999,39.113749999999996] | [-0.9749999999999999,-13.03125,-39.113749999999996] |
| P21 | p18 | [-0.7154235787499998,39.740423578750004] | [-0.7154235787499998,-13.03125,-39.740423578750004] |
| P22 | a4.center | [-0.08875066209538579,39.113750662095384] | [-0.08875066209538579,-13.03125,-39.113750662095384] |
| P23 | p19 | [-0.9749999999999999,39.113749999999996] | [-0.9749999999999999,-13.03125,-39.113749999999996] |
| P24 | p20 | [-0.9749999999999999,-39.113749999999996] | [-0.9749999999999999,-13.03125,39.113749999999996] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "a1.center"; center_at: [-0.08875066209540022,-39.1137506620954]; end: "p2"; end_at: [-0.08874999999999995,-40.0]; radius: 0.8862493379048471; start: "p1"; start_at: [-0.9749999999999999,-39.113749999999996] | false |
| l1 | line | P5 → P6 | false |
| a2 | arc | center: "a2.center"; center_at: [0.0887506620954005,-39.1137506620954]; end: "p7"; end_at: [0.9749999999999999,-39.113749999999996]; radius: 0.8862493379048488; start: "p6"; start_at: [0.08874999999999995,-40.0] | false |
| l2 | line | P11 → P12 | false |
| a3 | arc | center: "a3.center"; center_at: [0.08875066209538202,39.113750662095384]; end: "p12"; end_at: [0.08874999999999995,40.0]; radius: 0.8862493379048653; start: "p11"; start_at: [0.9749999999999999,39.113749999999996] | false |
| l3 | line | P17 → P18 | false |
| a4 | arc | center: "a4.center"; center_at: [-0.08875066209538579,39.113750662095384]; end: "p17"; end_at: [-0.9749999999999999,39.113749999999996]; radius: 0.886249337904863; start: "p16"; start_at: [-0.08874999999999995,40.0] | false |
| l4 | line | P23 → P24 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| point_on_curve | {"c":0,"id":"k1","name":"Coincident","p":3} |
| point_on_curve | {"c":2,"id":"k2","name":"Coincident","p":9} |
| point_on_curve | {"c":4,"id":"k3","name":"Coincident","p":15} |
| point_on_curve | {"c":6,"id":"k4","name":"Coincident","p":21} |


### Step 36 — feature 38: Extrude12

Extrude sketch 37 — join, 0.263125 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 37 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d48 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm |

### Step 37 — feature 39: d1_Hub75FrameCouplerMiddle__middle seam guide slice 8

Draw sketch on offset; 8 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 7) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d49 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 7) | -12.778125 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 39 — captured geometry](sketches/sketch-39.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-12.778125000000001,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-12.778125000000001,0.0] |
| P1 | p1 | [-0.95,-39.129999999999995] | [-0.95,-12.778125000000001,39.129999999999995] |
| P2 | p2 | [-0.07999999999999996,-40.0] | [-0.07999999999999996,-12.778125000000001,40.0] |
| P3 | p3 | [-0.6951830899999999,-39.74518309000001] | [-0.6951830899999999,-12.778125000000001,39.74518309000001] |
| P4 | a1.center | [-0.08000064995542944,-39.13000064995543] | [-0.08000064995542944,-12.778125000000001,39.13000064995543] |
| P5 | p4 | [-0.07999999999999996,-40.0] | [-0.07999999999999996,-12.778125000000001,40.0] |
| P6 | p5 | [0.07999999999999996,-40.0] | [0.07999999999999996,-12.778125000000001,40.0] |
| P7 | p6 | [0.07999999999999996,-40.0] | [0.07999999999999996,-12.778125000000001,40.0] |
| P8 | p7 | [0.95,-39.129999999999995] | [0.95,-12.778125000000001,39.129999999999995] |
| P9 | p8 | [0.6951830899999999,-39.74518309000001] | [0.6951830899999999,-12.778125000000001,39.74518309000001] |
| P10 | a2.center | [0.08000064995542966,-39.13000064995543] | [0.08000064995542966,-12.778125000000001,39.13000064995543] |
| P11 | p9 | [0.95,-39.129999999999995] | [0.95,-12.778125000000001,39.129999999999995] |
| P12 | p10 | [0.95,39.129999999999995] | [0.95,-12.778125000000001,-39.129999999999995] |
| P13 | p11 | [0.95,39.129999999999995] | [0.95,-12.778125000000001,-39.129999999999995] |
| P14 | p12 | [0.07999999999999996,40.0] | [0.07999999999999996,-12.778125000000001,-40.0] |
| P15 | p13 | [0.6951830899999999,39.745183090000005] | [0.6951830899999999,-12.778125000000001,-39.745183090000005] |
| P16 | a3.center | [0.08000064995542322,39.13000064995542] | [0.08000064995542322,-12.778125000000001,-39.13000064995542] |
| P17 | p14 | [0.07999999999999996,40.0] | [0.07999999999999996,-12.778125000000001,-40.0] |
| P18 | p15 | [-0.07999999999999996,40.0] | [-0.07999999999999996,-12.778125000000001,-40.0] |
| P19 | p16 | [-0.07999999999999996,40.0] | [-0.07999999999999996,-12.778125000000001,-40.0] |
| P20 | p17 | [-0.95,39.129999999999995] | [-0.95,-12.778125000000001,-39.129999999999995] |
| P21 | p18 | [-0.6951830899999999,39.745183090000005] | [-0.6951830899999999,-12.778125000000001,-39.745183090000005] |
| P22 | a4.center | [-0.08000064995541495,39.13000064995541] | [-0.08000064995541495,-12.778125000000001,-39.13000064995541] |
| P23 | p19 | [-0.95,39.129999999999995] | [-0.95,-12.778125000000001,-39.129999999999995] |
| P24 | p20 | [-0.95,-39.129999999999995] | [-0.95,-12.778125000000001,39.129999999999995] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "a1.center"; center_at: [-0.08000064995542944,-39.13000064995543]; end: "p2"; end_at: [-0.07999999999999996,-40.0]; radius: 0.8699993500448133; start: "p1"; start_at: [-0.95,-39.129999999999995] | false |
| l1 | line | P5 → P6 | false |
| a2 | arc | center: "a2.center"; center_at: [0.08000064995542966,-39.13000064995543]; end: "p7"; end_at: [0.95,-39.129999999999995]; radius: 0.8699993500448157; start: "p6"; start_at: [0.07999999999999996,-40.0] | false |
| l2 | line | P11 → P12 | false |
| a3 | arc | center: "a3.center"; center_at: [0.08000064995542322,39.13000064995542]; end: "p12"; end_at: [0.07999999999999996,40.0]; radius: 0.8699993500448195; start: "p11"; start_at: [0.95,39.129999999999995] | false |
| l3 | line | P17 → P18 | false |
| a4 | arc | center: "a4.center"; center_at: [-0.08000064995541495,39.13000064995541]; end: "p17"; end_at: [-0.95,39.129999999999995]; radius: 0.8699993500448299; start: "p16"; start_at: [-0.07999999999999996,40.0] | false |
| l4 | line | P23 → P24 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| point_on_curve | {"c":0,"id":"k1","name":"Coincident","p":3} |
| point_on_curve | {"c":2,"id":"k2","name":"Coincident","p":9} |
| point_on_curve | {"c":4,"id":"k3","name":"Coincident","p":15} |
| point_on_curve | {"c":6,"id":"k4","name":"Coincident","p":21} |


### Step 38 — feature 40: Extrude13

Extrude sketch 39 — join, 0.263125 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 39 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d50 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm |

### Step 39 — feature 41: d1_Hub75FrameCouplerMiddle__middle seam guide slice 9

Draw sketch on offset; 8 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 8) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d51 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 8) | -12.525 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 41 — captured geometry](sketches/sketch-41.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-12.525,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-12.525,0.0] |
| P1 | p1 | [-0.9249999999999999,-39.146249999999995] | [-0.9249999999999999,-12.525,39.146249999999995] |
| P2 | p2 | [-0.07124999999999997,-40.0] | [-0.07124999999999997,-12.525,40.0] |
| P3 | p3 | [-0.6749426012499999,-39.74994260125001] | [-0.6749426012499999,-12.525,39.74994260125001] |
| P4 | a1.center | [-0.07125063781545882,-39.146250637815456] | [-0.07125063781545882,-12.525,39.146250637815456] |
| P5 | p4 | [-0.07124999999999997,-40.0] | [-0.07124999999999997,-12.525,40.0] |
| P6 | p5 | [0.07124999999999997,-40.0] | [0.07124999999999997,-12.525,40.0] |
| P7 | p6 | [0.07124999999999997,-40.0] | [0.07124999999999997,-12.525,40.0] |
| P8 | p7 | [0.9249999999999999,-39.146249999999995] | [0.9249999999999999,-12.525,39.146249999999995] |
| P9 | p8 | [0.6749426012499999,-39.74994260125001] | [0.6749426012499999,-12.525,39.74994260125001] |
| P10 | a2.center | [0.07125063781545876,-39.146250637815456] | [0.07125063781545876,-12.525,39.146250637815456] |
| P11 | p9 | [0.9249999999999999,-39.146249999999995] | [0.9249999999999999,-12.525,39.146249999999995] |
| P12 | p10 | [0.9249999999999999,39.146249999999995] | [0.9249999999999999,-12.525,-39.146249999999995] |
| P13 | p11 | [0.9249999999999999,39.146249999999995] | [0.9249999999999999,-12.525,-39.146249999999995] |
| P14 | p12 | [0.07124999999999997,40.0] | [0.07124999999999997,-12.525,-40.0] |
| P15 | p13 | [0.6749426012499999,39.749942601250005] | [0.6749426012499999,-12.525,-39.749942601250005] |
| P16 | a3.center | [0.07125063781544061,39.14625063781544] | [0.07125063781544061,-12.525,-39.14625063781544] |
| P17 | p14 | [0.07124999999999997,40.0] | [0.07124999999999997,-12.525,-40.0] |
| P18 | p15 | [-0.07124999999999997,40.0] | [-0.07124999999999997,-12.525,-40.0] |
| P19 | p16 | [-0.07124999999999997,40.0] | [-0.07124999999999997,-12.525,-40.0] |
| P20 | p17 | [-0.9249999999999999,39.146249999999995] | [-0.9249999999999999,-12.525,-39.146249999999995] |
| P21 | p18 | [-0.6749426012499999,39.749942601250005] | [-0.6749426012499999,-12.525,-39.749942601250005] |
| P22 | a4.center | [-0.07125063781544416,39.14625063781544] | [-0.07125063781544416,-12.525,-39.14625063781544] |
| P23 | p19 | [-0.9249999999999999,39.146249999999995] | [-0.9249999999999999,-12.525,-39.146249999999995] |
| P24 | p20 | [-0.9249999999999999,-39.146249999999995] | [-0.9249999999999999,-12.525,39.146249999999995] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "a1.center"; center_at: [-0.07125063781545882,-39.146250637815456]; end: "p2"; end_at: [-0.07124999999999997,-40.0]; radius: 0.8537493621847794; start: "p1"; start_at: [-0.9249999999999999,-39.146249999999995] | false |
| l1 | line | P5 → P6 | false |
| a2 | arc | center: "a2.center"; center_at: [0.07125063781545876,-39.146250637815456]; end: "p7"; end_at: [0.9249999999999999,-39.146249999999995]; radius: 0.8537493621847825; start: "p6"; start_at: [0.07124999999999997,-40.0] | false |
| l2 | line | P11 → P12 | false |
| a3 | arc | center: "a3.center"; center_at: [0.07125063781544061,39.14625063781544]; end: "p12"; end_at: [0.07124999999999997,40.0]; radius: 0.8537493621847976; start: "p11"; start_at: [0.9249999999999999,39.146249999999995] | false |
| l3 | line | P17 → P18 | false |
| a4 | arc | center: "a4.center"; center_at: [-0.07125063781544416,39.14625063781544]; end: "p17"; end_at: [-0.9249999999999999,39.146249999999995]; radius: 0.8537493621847967; start: "p16"; start_at: [-0.07124999999999997,40.0] | false |
| l4 | line | P23 → P24 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| point_on_curve | {"c":0,"id":"k1","name":"Coincident","p":3} |
| point_on_curve | {"c":2,"id":"k2","name":"Coincident","p":9} |
| point_on_curve | {"c":4,"id":"k3","name":"Coincident","p":15} |
| point_on_curve | {"c":6,"id":"k4","name":"Coincident","p":21} |


### Step 40 — feature 42: Extrude14

Extrude sketch 41 — join, 0.263125 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 41 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d52 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm |

### Step 41 — feature 43: d1_Hub75FrameCouplerMiddle__middle seam guide slice 10

Draw sketch on offset; 8 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 9) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d53 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 9) | -12.271875 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 43 — captured geometry](sketches/sketch-43.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-12.271875000000001,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-12.271875000000001,0.0] |
| P1 | p1 | [-0.8999999999999999,-39.162499999999994] | [-0.8999999999999999,-12.271875000000001,39.162499999999994] |
| P2 | p2 | [-0.06249999999999997,-40.0] | [-0.06249999999999997,-12.271875000000001,40.0] |
| P3 | p3 | [-0.6547021124999999,-39.75470211250001] | [-0.6547021124999999,-12.271875000000001,39.75470211250001] |
| P4 | a1.center | [-0.06250062567548781,-39.162500625675484] | [-0.06250062567548781,-12.271875000000001,39.162500625675484] |
| P5 | p4 | [-0.06249999999999997,-40.0] | [-0.06249999999999997,-12.271875000000001,40.0] |
| P6 | p5 | [0.06249999999999997,-40.0] | [0.06249999999999997,-12.271875000000001,40.0] |
| P7 | p6 | [0.06249999999999997,-40.0] | [0.06249999999999997,-12.271875000000001,40.0] |
| P8 | p7 | [0.8999999999999999,-39.162499999999994] | [0.8999999999999999,-12.271875000000001,39.162499999999994] |
| P9 | p8 | [0.6547021124999999,-39.75470211250001] | [0.6547021124999999,-12.271875000000001,39.75470211250001] |
| P10 | a2.center | [0.06250062567548781,-39.162500625675484] | [0.06250062567548781,-12.271875000000001,39.162500625675484] |
| P11 | p9 | [0.8999999999999999,-39.162499999999994] | [0.8999999999999999,-12.271875000000001,39.162499999999994] |
| P12 | p10 | [0.8999999999999999,39.162499999999994] | [0.8999999999999999,-12.271875000000001,-39.162499999999994] |
| P13 | p11 | [0.8999999999999999,39.162499999999994] | [0.8999999999999999,-12.271875000000001,-39.162499999999994] |
| P14 | p12 | [0.06249999999999997,40.0] | [0.06249999999999997,-12.271875000000001,-40.0] |
| P15 | p13 | [0.6547021124999999,39.754702112500006] | [0.6547021124999999,-12.271875000000001,-39.754702112500006] |
| P16 | a3.center | [0.0625006256754817,39.162500625675484] | [0.0625006256754817,-12.271875000000001,-39.162500625675484] |
| P17 | p14 | [0.06249999999999997,40.0] | [0.06249999999999997,-12.271875000000001,-40.0] |
| P18 | p15 | [-0.06249999999999997,40.0] | [-0.06249999999999997,-12.271875000000001,-40.0] |
| P19 | p16 | [-0.06249999999999997,40.0] | [-0.06249999999999997,-12.271875000000001,-40.0] |
| P20 | p17 | [-0.8999999999999999,39.162499999999994] | [-0.8999999999999999,-12.271875000000001,-39.162499999999994] |
| P21 | p18 | [-0.6547021124999999,39.754702112500006] | [-0.6547021124999999,-12.271875000000001,-39.754702112500006] |
| P22 | a4.center | [-0.06250062567547315,39.16250062567547] | [-0.06250062567547315,-12.271875000000001,-39.16250062567547] |
| P23 | p19 | [-0.8999999999999999,39.162499999999994] | [-0.8999999999999999,-12.271875000000001,-39.162499999999994] |
| P24 | p20 | [-0.8999999999999999,-39.162499999999994] | [-0.8999999999999999,-12.271875000000001,39.162499999999994] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "a1.center"; center_at: [-0.06250062567548781,-39.162500625675484]; end: "p2"; end_at: [-0.06249999999999997,-40.0]; radius: 0.8374993743247457; start: "p1"; start_at: [-0.8999999999999999,-39.162499999999994] | false |
| l1 | line | P5 → P6 | false |
| a2 | arc | center: "a2.center"; center_at: [0.06250062567548781,-39.162500625675484]; end: "p7"; end_at: [0.8999999999999999,-39.162499999999994]; radius: 0.8374993743247493; start: "p6"; start_at: [0.06249999999999997,-40.0] | false |
| l2 | line | P11 → P12 | false |
| a3 | arc | center: "a3.center"; center_at: [0.0625006256754817,39.162500625675484]; end: "p12"; end_at: [0.06249999999999997,40.0]; radius: 0.837499374324752; start: "p11"; start_at: [0.8999999999999999,39.162499999999994] | false |
| l3 | line | P17 → P18 | false |
| a4 | arc | center: "a4.center"; center_at: [-0.06250062567547315,39.16250062567547]; end: "p17"; end_at: [-0.8999999999999999,39.162499999999994]; radius: 0.8374993743247635; start: "p16"; start_at: [-0.06249999999999997,40.0] | false |
| l4 | line | P23 → P24 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| point_on_curve | {"c":0,"id":"k1","name":"Coincident","p":3} |
| point_on_curve | {"c":2,"id":"k2","name":"Coincident","p":9} |
| point_on_curve | {"c":4,"id":"k3","name":"Coincident","p":15} |
| point_on_curve | {"c":6,"id":"k4","name":"Coincident","p":21} |


### Step 42 — feature 44: Extrude15

Extrude sketch 43 — join, 0.263125 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 43 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d54 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm |

### Step 43 — feature 45: d1_Hub75FrameCouplerMiddle__middle seam guide slice 11

Draw sketch on offset; 8 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 10) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d55 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 10) | -12.01875 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 45 — captured geometry](sketches/sketch-45.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-12.01875,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-12.01875,0.0] |
| P1 | p1 | [-0.8749999999999999,-39.178749999999994] | [-0.8749999999999999,-12.01875,39.178749999999994] |
| P2 | p2 | [-0.05374999999999998,-40.0] | [-0.05374999999999998,-12.01875,40.0] |
| P3 | p3 | [-0.6344616237499999,-39.75946162375001] | [-0.6344616237499999,-12.01875,39.75946162375001] |
| P4 | a1.center | [-0.05375061353551719,-39.17875061353552] | [-0.05375061353551719,-12.01875,39.17875061353552] |
| P5 | p4 | [-0.05374999999999998,-40.0] | [-0.05374999999999998,-12.01875,40.0] |
| P6 | p5 | [0.05374999999999998,-40.0] | [0.05374999999999998,-12.01875,40.0] |
| P7 | p6 | [0.05374999999999998,-40.0] | [0.05374999999999998,-12.01875,40.0] |
| P8 | p7 | [0.8749999999999999,-39.178749999999994] | [0.8749999999999999,-12.01875,39.178749999999994] |
| P9 | p8 | [0.6344616237499999,-39.75946162375001] | [0.6344616237499999,-12.01875,39.75946162375001] |
| P10 | a2.center | [0.05375061353551713,-39.17875061353552] | [0.05375061353551713,-12.01875,39.17875061353552] |
| P11 | p9 | [0.8749999999999999,-39.178749999999994] | [0.8749999999999999,-12.01875,39.178749999999994] |
| P12 | p10 | [0.8749999999999999,39.178749999999994] | [0.8749999999999999,-12.01875,-39.178749999999994] |
| P13 | p11 | [0.8749999999999999,39.178749999999994] | [0.8749999999999999,-12.01875,-39.178749999999994] |
| P14 | p12 | [0.05374999999999998,40.0] | [0.05374999999999998,-12.01875,-40.0] |
| P15 | p13 | [0.6344616237499999,39.759461623750006] | [0.6344616237499999,-12.01875,-39.759461623750006] |
| P16 | a3.center | [0.053750613535498815,39.1787506135355] | [0.053750613535498815,-12.01875,-39.1787506135355] |
| P17 | p14 | [0.05374999999999998,40.0] | [0.05374999999999998,-12.01875,-40.0] |
| P18 | p15 | [-0.05374999999999998,40.0] | [-0.05374999999999998,-12.01875,-40.0] |
| P19 | p16 | [-0.05374999999999998,40.0] | [-0.05374999999999998,-12.01875,-40.0] |
| P20 | p17 | [-0.8749999999999999,39.178749999999994] | [-0.8749999999999999,-12.01875,-39.178749999999994] |
| P21 | p18 | [-0.6344616237499999,39.759461623750006] | [-0.6344616237499999,-12.01875,-39.759461623750006] |
| P22 | a4.center | [-0.05375061353550242,39.178750613535506] | [-0.05375061353550242,-12.01875,-39.178750613535506] |
| P23 | p19 | [-0.8749999999999999,39.178749999999994] | [-0.8749999999999999,-12.01875,-39.178749999999994] |
| P24 | p20 | [-0.8749999999999999,-39.178749999999994] | [-0.8749999999999999,-12.01875,39.178749999999994] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "a1.center"; center_at: [-0.05375061353551719,-39.17875061353552]; end: "p2"; end_at: [-0.05374999999999998,-40.0]; radius: 0.8212493864647119; start: "p1"; start_at: [-0.8749999999999999,-39.178749999999994] | false |
| l1 | line | P5 → P6 | false |
| a2 | arc | center: "a2.center"; center_at: [0.05375061353551713,-39.17875061353552]; end: "p7"; end_at: [0.8749999999999999,-39.178749999999994]; radius: 0.821249386464709; start: "p6"; start_at: [0.05374999999999998,-40.0] | false |
| l2 | line | P11 → P12 | false |
| a3 | arc | center: "a3.center"; center_at: [0.053750613535498815,39.1787506135355]; end: "p12"; end_at: [0.05374999999999998,40.0]; radius: 0.8212493864647302; start: "p11"; start_at: [0.8749999999999999,39.178749999999994] | false |
| l3 | line | P17 → P18 | false |
| a4 | arc | center: "a4.center"; center_at: [-0.05375061353550242,39.178750613535506]; end: "p17"; end_at: [-0.8749999999999999,39.178749999999994]; radius: 0.8212493864647232; start: "p16"; start_at: [-0.05374999999999998,40.0] | false |
| l4 | line | P23 → P24 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| point_on_curve | {"c":0,"id":"k1","name":"Coincident","p":3} |
| point_on_curve | {"c":2,"id":"k2","name":"Coincident","p":9} |
| point_on_curve | {"c":4,"id":"k3","name":"Coincident","p":15} |
| point_on_curve | {"c":6,"id":"k4","name":"Coincident","p":21} |


### Step 44 — feature 46: Extrude16

Extrude sketch 45 — join, 0.263125 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 45 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d56 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm |

### Step 45 — feature 47: d1_Hub75FrameCouplerMiddle__middle seam guide slice 12

Draw sketch on offset; 8 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 11) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d57 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 11) | -11.765625 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 47 — captured geometry](sketches/sketch-47.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-11.765625,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-11.765625,0.0] |
| P1 | p1 | [-0.8499999999999999,-39.19499999999999] | [-0.8499999999999999,-11.765625,39.19499999999999] |
| P2 | p2 | [-0.044999999999999984,-40.0] | [-0.044999999999999984,-11.765625,40.0] |
| P3 | p3 | [-0.614221135,-39.764221135000014] | [-0.614221135,-11.765625,39.764221135000014] |
| P4 | a1.center | [-0.04500060139554635,-39.19500060139555] | [-0.04500060139554635,-11.765625,39.19500060139555] |
| P5 | p4 | [-0.044999999999999984,-40.0] | [-0.044999999999999984,-11.765625,40.0] |
| P6 | p5 | [0.044999999999999984,-40.0] | [0.044999999999999984,-11.765625,40.0] |
| P7 | p6 | [0.044999999999999984,-40.0] | [0.044999999999999984,-11.765625,40.0] |
| P8 | p7 | [0.8499999999999999,-39.19499999999999] | [0.8499999999999999,-11.765625,39.19499999999999] |
| P9 | p8 | [0.614221135,-39.764221135000014] | [0.614221135,-11.765625,39.764221135000014] |
| P10 | a2.center | [0.0450006013955464,-39.19500060139555] | [0.0450006013955464,-11.765625,39.19500060139555] |
| P11 | p9 | [0.8499999999999999,-39.19499999999999] | [0.8499999999999999,-11.765625,39.19499999999999] |
| P12 | p10 | [0.8499999999999999,39.19499999999999] | [0.8499999999999999,-11.765625,-39.19499999999999] |
| P13 | p11 | [0.8499999999999999,39.19499999999999] | [0.8499999999999999,-11.765625,-39.19499999999999] |
| P14 | p12 | [0.044999999999999984,40.0] | [0.044999999999999984,-11.765625,-40.0] |
| P15 | p13 | [0.614221135,39.764221135] | [0.614221135,-11.765625,-39.764221135] |
| P16 | a3.center | [0.045000601395522144,39.19500060139552] | [0.045000601395522144,-11.765625,-39.19500060139552] |
| P17 | p14 | [0.044999999999999984,40.0] | [0.044999999999999984,-11.765625,-40.0] |
| P18 | p15 | [-0.044999999999999984,40.0] | [-0.044999999999999984,-11.765625,-40.0] |
| P19 | p16 | [-0.044999999999999984,40.0] | [-0.044999999999999984,-11.765625,-40.0] |
| P20 | p17 | [-0.8499999999999999,39.19499999999999] | [-0.8499999999999999,-11.765625,-39.19499999999999] |
| P21 | p18 | [-0.614221135,39.764221135] | [-0.614221135,-11.765625,-39.764221135] |
| P22 | a4.center | [-0.04500060139552209,39.19500060139552] | [-0.04500060139552209,-11.765625,-39.19500060139552] |
| P23 | p19 | [-0.8499999999999999,39.19499999999999] | [-0.8499999999999999,-11.765625,-39.19499999999999] |
| P24 | p20 | [-0.8499999999999999,-39.19499999999999] | [-0.8499999999999999,-11.765625,39.19499999999999] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "a1.center"; center_at: [-0.04500060139554635,-39.19500060139555]; end: "p2"; end_at: [-0.044999999999999984,-40.0]; radius: 0.8049993986046781; start: "p1"; start_at: [-0.8499999999999999,-39.19499999999999] | false |
| l1 | line | P5 → P6 | false |
| a2 | arc | center: "a2.center"; center_at: [0.0450006013955464,-39.19500060139555]; end: "p7"; end_at: [0.8499999999999999,-39.19499999999999]; radius: 0.8049993986046758; start: "p6"; start_at: [0.044999999999999984,-40.0] | false |
| l2 | line | P11 → P12 | false |
| a3 | arc | center: "a3.center"; center_at: [0.045000601395522144,39.19500060139552]; end: "p12"; end_at: [0.044999999999999984,40.0]; radius: 0.8049993986047023; start: "p11"; start_at: [0.8499999999999999,39.19499999999999] | false |
| l3 | line | P17 → P18 | false |
| a4 | arc | center: "a4.center"; center_at: [-0.04500060139552209,39.19500060139552]; end: "p17"; end_at: [-0.8499999999999999,39.19499999999999]; radius: 0.8049993986047043; start: "p16"; start_at: [-0.044999999999999984,40.0] | false |
| l4 | line | P23 → P24 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| point_on_curve | {"c":0,"id":"k1","name":"Coincident","p":3} |
| point_on_curve | {"c":2,"id":"k2","name":"Coincident","p":9} |
| point_on_curve | {"c":4,"id":"k3","name":"Coincident","p":15} |
| point_on_curve | {"c":6,"id":"k4","name":"Coincident","p":21} |


### Step 46 — feature 48: Extrude17

Extrude sketch 47 — join, 0.263125 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 47 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d58 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm |

### Step 47 — feature 49: d1_Hub75FrameCouplerMiddle__middle seam guide slice 13

Draw sketch on offset; 8 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 12) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d59 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 12) | -11.5125 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 49 — captured geometry](sketches/sketch-49.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-11.512500000000001,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-11.512500000000001,0.0] |
| P1 | p1 | [-0.825,-39.21124999999999] | [-0.825,-11.512500000000001,39.21124999999999] |
| P2 | p2 | [-0.03624999999999999,-40.0] | [-0.03624999999999999,-11.512500000000001,40.0] |
| P3 | p3 | [-0.5939806462499999,-39.768980646250014] | [-0.5939806462499999,-11.512500000000001,39.768980646250014] |
| P4 | a1.center | [-0.03625058925557528,-39.21125058925558] | [-0.03625058925557528,-11.512500000000001,39.21125058925558] |
| P5 | p4 | [-0.03624999999999999,-40.0] | [-0.03624999999999999,-11.512500000000001,40.0] |
| P6 | p5 | [0.03624999999999999,-40.0] | [0.03624999999999999,-11.512500000000001,40.0] |
| P7 | p6 | [0.03624999999999999,-40.0] | [0.03624999999999999,-11.512500000000001,40.0] |
| P8 | p7 | [0.825,-39.21124999999999] | [0.825,-11.512500000000001,39.21124999999999] |
| P9 | p8 | [0.5939806462499999,-39.768980646250014] | [0.5939806462499999,-11.512500000000001,39.768980646250014] |
| P10 | a2.center | [0.03625058925557534,-39.21125058925558] | [0.03625058925557534,-11.512500000000001,39.21125058925558] |
| P11 | p9 | [0.825,-39.21124999999999] | [0.825,-11.512500000000001,39.21124999999999] |
| P12 | p10 | [0.825,39.21124999999999] | [0.825,-11.512500000000001,-39.21124999999999] |
| P13 | p11 | [0.825,39.21124999999999] | [0.825,-11.512500000000001,-39.21124999999999] |
| P14 | p12 | [0.03624999999999999,40.0] | [0.03624999999999999,-11.512500000000001,-40.0] |
| P15 | p13 | [0.5939806462499999,39.76898064625] | [0.5939806462499999,-11.512500000000001,-39.76898064625] |
| P16 | a3.center | [0.036250589255551025,39.21125058925555] | [0.036250589255551025,-11.512500000000001,-39.21125058925555] |
| P17 | p14 | [0.03624999999999999,40.0] | [0.03624999999999999,-11.512500000000001,-40.0] |
| P18 | p15 | [-0.03624999999999999,40.0] | [-0.03624999999999999,-11.512500000000001,-40.0] |
| P19 | p16 | [-0.03624999999999999,40.0] | [-0.03624999999999999,-11.512500000000001,-40.0] |
| P20 | p17 | [-0.825,39.21124999999999] | [-0.825,-11.512500000000001,-39.21124999999999] |
| P21 | p18 | [-0.5939806462499999,39.76898064625] | [-0.5939806462499999,-11.512500000000001,-39.76898064625] |
| P22 | a4.center | [-0.03625058925555108,39.21125058925555] | [-0.03625058925555108,-11.512500000000001,-39.21125058925555] |
| P23 | p19 | [-0.825,39.21124999999999] | [-0.825,-11.512500000000001,-39.21124999999999] |
| P24 | p20 | [-0.825,-39.21124999999999] | [-0.825,-11.512500000000001,39.21124999999999] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "a1.center"; center_at: [-0.03625058925557528,-39.21125058925558]; end: "p2"; end_at: [-0.03624999999999999,-40.0]; radius: 0.7887494107446448; start: "p1"; start_at: [-0.825,-39.21124999999999] | false |
| l1 | line | P5 → P6 | false |
| a2 | arc | center: "a2.center"; center_at: [0.03625058925557534,-39.21125058925558]; end: "p7"; end_at: [0.825,-39.21124999999999]; radius: 0.7887494107446428; start: "p6"; start_at: [0.03624999999999999,-40.0] | false |
| l2 | line | P11 → P12 | false |
| a3 | arc | center: "a3.center"; center_at: [0.036250589255551025,39.21125058925555]; end: "p12"; end_at: [0.03624999999999999,40.0]; radius: 0.7887494107446691; start: "p11"; start_at: [0.825,39.21124999999999] | false |
| l3 | line | P17 → P18 | false |
| a4 | arc | center: "a4.center"; center_at: [-0.03625058925555108,39.21125058925555]; end: "p17"; end_at: [-0.825,39.21124999999999]; radius: 0.7887494107446712; start: "p16"; start_at: [-0.03624999999999999,40.0] | false |
| l4 | line | P23 → P24 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| point_on_curve | {"c":0,"id":"k1","name":"Coincident","p":3} |
| point_on_curve | {"c":2,"id":"k2","name":"Coincident","p":9} |
| point_on_curve | {"c":4,"id":"k3","name":"Coincident","p":15} |
| point_on_curve | {"c":6,"id":"k4","name":"Coincident","p":21} |


### Step 48 — feature 50: Extrude18

Extrude sketch 49 — join, 0.263125 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 49 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d60 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm |

### Step 49 — feature 51: d1_Hub75FrameCouplerMiddle__middle seam guide slice 14

Draw sketch on offset; 8 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 13) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d61 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 13) | -11.259375 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 51 — captured geometry](sketches/sketch-51.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-11.259375,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-11.259375,0.0] |
| P1 | p1 | [-0.7999999999999998,-39.22749999999999] | [-0.7999999999999998,-11.259375,39.22749999999999] |
| P2 | p2 | [-0.027499999999999997,-40.0] | [-0.027499999999999997,-11.259375,40.0] |
| P3 | p3 | [-0.5737401575,-39.773740157500015] | [-0.5737401575,-11.259375,39.773740157500015] |
| P4 | a1.center | [-0.027500577115604663,-39.227500577115606] | [-0.027500577115604663,-11.259375,39.227500577115606] |
| P5 | p4 | [-0.027499999999999997,-40.0] | [-0.027499999999999997,-11.259375,40.0] |
| P6 | p5 | [0.027499999999999997,-40.0] | [0.027499999999999997,-11.259375,40.0] |
| P7 | p6 | [0.027499999999999997,-40.0] | [0.027499999999999997,-11.259375,40.0] |
| P8 | p7 | [0.7999999999999998,-39.22749999999999] | [0.7999999999999998,-11.259375,39.22749999999999] |
| P9 | p8 | [0.5737401575,-39.773740157500015] | [0.5737401575,-11.259375,39.773740157500015] |
| P10 | a2.center | [0.027500577115604552,-39.227500577115606] | [0.027500577115604552,-11.259375,39.227500577115606] |
| P11 | p9 | [0.7999999999999998,-39.22749999999999] | [0.7999999999999998,-11.259375,39.22749999999999] |
| P12 | p10 | [0.7999999999999998,39.22749999999999] | [0.7999999999999998,-11.259375,-39.22749999999999] |
| P13 | p11 | [0.7999999999999998,39.22749999999999] | [0.7999999999999998,-11.259375,-39.22749999999999] |
| P14 | p12 | [0.027499999999999997,40.0] | [0.027499999999999997,-11.259375,-40.0] |
| P15 | p13 | [0.5737401575,39.7737401575] | [0.5737401575,-11.259375,-39.7737401575] |
| P16 | a3.center | [0.027500577115580294,39.22750057711558] | [0.027500577115580294,-11.259375,-39.22750057711558] |
| P17 | p14 | [0.027499999999999997,40.0] | [0.027499999999999997,-11.259375,-40.0] |
| P18 | p15 | [-0.027499999999999997,40.0] | [-0.027499999999999997,-11.259375,-40.0] |
| P19 | p16 | [-0.027499999999999997,40.0] | [-0.027499999999999997,-11.259375,-40.0] |
| P20 | p17 | [-0.7999999999999998,39.22749999999999] | [-0.7999999999999998,-11.259375,-39.22749999999999] |
| P21 | p18 | [-0.5737401575,39.7737401575] | [-0.5737401575,-11.259375,-39.7737401575] |
| P22 | a4.center | [-0.02750057711558046,39.22750057711558] | [-0.02750057711558046,-11.259375,-39.22750057711558] |
| P23 | p19 | [-0.7999999999999998,39.22749999999999] | [-0.7999999999999998,-11.259375,-39.22749999999999] |
| P24 | p20 | [-0.7999999999999998,-39.22749999999999] | [-0.7999999999999998,-11.259375,39.22749999999999] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "a1.center"; center_at: [-0.027500577115604663,-39.227500577115606]; end: "p2"; end_at: [-0.027499999999999997,-40.0]; radius: 0.7724994228846107; start: "p1"; start_at: [-0.7999999999999998,-39.22749999999999] | false |
| l1 | line | P5 → P6 | false |
| a2 | arc | center: "a2.center"; center_at: [0.027500577115604552,-39.227500577115606]; end: "p7"; end_at: [0.7999999999999998,-39.22749999999999]; radius: 0.7724994228846096; start: "p6"; start_at: [0.027499999999999997,-40.0] | false |
| l2 | line | P11 → P12 | false |
| a3 | arc | center: "a3.center"; center_at: [0.027500577115580294,39.22750057711558]; end: "p12"; end_at: [0.027499999999999997,40.0]; radius: 0.7724994228846351; start: "p11"; start_at: [0.7999999999999998,39.22749999999999] | false |
| l3 | line | P17 → P18 | false |
| a4 | arc | center: "a4.center"; center_at: [-0.02750057711558046,39.22750057711558]; end: "p17"; end_at: [-0.7999999999999998,39.22749999999999]; radius: 0.772499422884638; start: "p16"; start_at: [-0.027499999999999997,40.0] | false |
| l4 | line | P23 → P24 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| point_on_curve | {"c":0,"id":"k1","name":"Coincident","p":3} |
| point_on_curve | {"c":2,"id":"k2","name":"Coincident","p":9} |
| point_on_curve | {"c":4,"id":"k3","name":"Coincident","p":15} |
| point_on_curve | {"c":6,"id":"k4","name":"Coincident","p":21} |


### Step 50 — feature 52: Extrude19

Extrude sketch 51 — join, 0.263125 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 51 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d62 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm |

### Step 51 — feature 53: d1_Hub75FrameCouplerMiddle__middle seam guide slice 15

Draw sketch on offset; 8 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 14) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d63 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 14) | -11.00625 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 53 — captured geometry](sketches/sketch-53.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-11.006250000000001,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-11.006250000000001,0.0] |
| P1 | p1 | [-0.7749999999999999,-39.24374999999999] | [-0.7749999999999999,-11.006250000000001,39.24374999999999] |
| P2 | p2 | [-0.01874999999999999,-40.0] | [-0.01874999999999999,-11.006250000000001,40.0] |
| P3 | p3 | [-0.55349966875,-39.778499668750015] | [-0.55349966875,-11.006250000000001,39.778499668750015] |
| P4 | a1.center | [-0.018750564975633766,-39.243750564975635] | [-0.018750564975633766,-11.006250000000001,39.243750564975635] |
| P5 | p4 | [-0.01874999999999999,-40.0] | [-0.01874999999999999,-11.006250000000001,40.0] |
| P6 | p5 | [0.01874999999999999,-40.0] | [0.01874999999999999,-11.006250000000001,40.0] |
| P7 | p6 | [0.01874999999999999,-40.0] | [0.01874999999999999,-11.006250000000001,40.0] |
| P8 | p7 | [0.7749999999999999,-39.24374999999999] | [0.7749999999999999,-11.006250000000001,39.24374999999999] |
| P9 | p8 | [0.55349966875,-39.778499668750015] | [0.55349966875,-11.006250000000001,39.778499668750015] |
| P10 | a2.center | [0.018750564975633766,-39.243750564975635] | [0.018750564975633766,-11.006250000000001,39.243750564975635] |
| P11 | p9 | [0.7749999999999999,-39.24374999999999] | [0.7749999999999999,-11.006250000000001,39.24374999999999] |
| P12 | p10 | [0.7749999999999999,39.24374999999999] | [0.7749999999999999,-11.006250000000001,-39.24374999999999] |
| P13 | p11 | [0.7749999999999999,39.24374999999999] | [0.7749999999999999,-11.006250000000001,-39.24374999999999] |
| P14 | p12 | [0.01874999999999999,40.0] | [0.01874999999999999,-11.006250000000001,-40.0] |
| P15 | p13 | [0.55349966875,39.77849966875] | [0.55349966875,-11.006250000000001,-39.77849966875] |
| P16 | a3.center | [0.018750564975609618,39.243750564975606] | [0.018750564975609618,-11.006250000000001,-39.243750564975606] |
| P17 | p14 | [0.01874999999999999,40.0] | [0.01874999999999999,-11.006250000000001,-40.0] |
| P18 | p15 | [-0.01874999999999999,40.0] | [-0.01874999999999999,-11.006250000000001,-40.0] |
| P19 | p16 | [-0.01874999999999999,40.0] | [-0.01874999999999999,-11.006250000000001,-40.0] |
| P20 | p17 | [-0.7749999999999999,39.24374999999999] | [-0.7749999999999999,-11.006250000000001,-39.24374999999999] |
| P21 | p18 | [-0.55349966875,39.77849966875] | [-0.55349966875,-11.006250000000001,-39.77849966875] |
| P22 | a4.center | [-0.018750564975609507,39.243750564975606] | [-0.018750564975609507,-11.006250000000001,-39.243750564975606] |
| P23 | p19 | [-0.7749999999999999,39.24374999999999] | [-0.7749999999999999,-11.006250000000001,-39.24374999999999] |
| P24 | p20 | [-0.7749999999999999,-39.24374999999999] | [-0.7749999999999999,-11.006250000000001,39.24374999999999] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "a1.center"; center_at: [-0.018750564975633766,-39.243750564975635]; end: "p2"; end_at: [-0.01874999999999999,-40.0]; radius: 0.7562494350245772; start: "p1"; start_at: [-0.7749999999999999,-39.24374999999999] | false |
| l1 | line | P5 → P6 | false |
| a2 | arc | center: "a2.center"; center_at: [0.018750564975633766,-39.243750564975635]; end: "p7"; end_at: [0.7749999999999999,-39.24374999999999]; radius: 0.7562494350245764; start: "p6"; start_at: [0.01874999999999999,-40.0] | false |
| l2 | line | P11 → P12 | false |
| a3 | arc | center: "a3.center"; center_at: [0.018750564975609618,39.243750564975606]; end: "p12"; end_at: [0.01874999999999999,40.0]; radius: 0.7562494350246013; start: "p11"; start_at: [0.7749999999999999,39.24374999999999] | false |
| l3 | line | P17 → P18 | false |
| a4 | arc | center: "a4.center"; center_at: [-0.018750564975609507,39.243750564975606]; end: "p17"; end_at: [-0.7749999999999999,39.24374999999999]; radius: 0.7562494350246048; start: "p16"; start_at: [-0.01874999999999999,40.0] | false |
| l4 | line | P23 → P24 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| point_on_curve | {"c":0,"id":"k1","name":"Coincident","p":3} |
| point_on_curve | {"c":2,"id":"k2","name":"Coincident","p":9} |
| point_on_curve | {"c":4,"id":"k3","name":"Coincident","p":15} |
| point_on_curve | {"c":6,"id":"k4","name":"Coincident","p":21} |


### Step 52 — feature 54: Extrude20

Extrude sketch 53 — join, 0.263125 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 53 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d64 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm |

### Step 53 — feature 55: d1_Hub75FrameCouplerMiddle__middle seam guide slice 16

Draw sketch on offset; 8 captured curves.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Plane / Base (native XYZ) | {"name":"XZ","type":"origin"} |
| Plane / Distance expression | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 15) |
| Plane / Type | offset |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Offset | d65 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 15) | -10.753125 | mm |

Detail fields reported as omitted by timeline inspection: [{"field":"sketch","what":"the sketch geometry (sketch.inspect; edit it with the sketch commands)"}]
Sketch geometry is captured separately below.

**Sketch geometry**

![Sketch 55 — captured geometry](sketches/sketch-55.svg)

Displayed in world X/Z axes. Equal scale; dashed lines are construction geometry. Not drawn: a1:arc, a2:arc, a3:arc, a4:arc. See captured geometry.

| World frame | XYZ |
| --- | --- |
| Origin | [0.0,-10.753125,0.0] |
| Local u direction | [1.0,0.0,0.0] |
| Local v direction | [0.0,0.0,-1.0] |

Local u/v coordinates are not world X/Y. World XYZ below is captured separately.

| Point | Native ID | Local (u,v) | World (X,Y,Z) |
| --- | --- | --- | --- |
| Origin | origin | [0.0,0.0] | [0.0,-10.753125,0.0] |
| P1 | p1 | [-0.7499999999999999,-39.25999999999999] | [-0.7499999999999999,-10.753125,39.25999999999999] |
| P2 | p2 | [-0.010000000000000009,-40.0] | [-0.010000000000000009,-10.753125,40.0] |
| P3 | p3 | [-0.5332591799999999,-39.783259180000016] | [-0.5332591799999999,-10.753125,39.783259180000016] |
| P4 | a1.center | [-0.010000552835662757,-39.26000055283566] | [-0.010000552835662757,-10.753125,39.26000055283566] |
| P5 | p4 | [-0.010000000000000009,-40.0] | [-0.010000000000000009,-10.753125,40.0] |
| P6 | p5 | [0.010000000000000009,-40.0] | [0.010000000000000009,-10.753125,40.0] |
| P7 | p6 | [0.010000000000000009,-40.0] | [0.010000000000000009,-10.753125,40.0] |
| P8 | p7 | [0.7499999999999999,-39.25999999999999] | [0.7499999999999999,-10.753125,39.25999999999999] |
| P9 | p8 | [0.5332591799999999,-39.783259180000016] | [0.5332591799999999,-10.753125,39.783259180000016] |
| P10 | a2.center | [0.010000552835662868,-39.26000055283566] | [0.010000552835662868,-10.753125,39.26000055283566] |
| P11 | p9 | [0.7499999999999999,-39.25999999999999] | [0.7499999999999999,-10.753125,39.25999999999999] |
| P12 | p10 | [0.7499999999999999,39.25999999999999] | [0.7499999999999999,-10.753125,-39.25999999999999] |
| P13 | p11 | [0.7499999999999999,39.25999999999999] | [0.7499999999999999,-10.753125,-39.25999999999999] |
| P14 | p12 | [0.010000000000000009,40.0] | [0.010000000000000009,-10.753125,-40.0] |
| P15 | p13 | [0.5332591799999999,39.78325918] | [0.5332591799999999,-10.753125,-39.78325918] |
| P16 | a3.center | [0.010000552835638443,39.26000055283564] | [0.010000552835638443,-10.753125,-39.26000055283564] |
| P17 | p14 | [0.010000000000000009,40.0] | [0.010000000000000009,-10.753125,-40.0] |
| P18 | p15 | [-0.010000000000000009,40.0] | [-0.010000000000000009,-10.753125,-40.0] |
| P19 | p16 | [-0.010000000000000009,40.0] | [-0.010000000000000009,-10.753125,-40.0] |
| P20 | p17 | [-0.7499999999999999,39.25999999999999] | [-0.7499999999999999,-10.753125,-39.25999999999999] |
| P21 | p18 | [-0.5332591799999999,39.78325918] | [-0.5332591799999999,-10.753125,-39.78325918] |
| P22 | a4.center | [-0.010000552835638665,39.26000055283564] | [-0.010000552835638665,-10.753125,-39.26000055283564] |
| P23 | p19 | [-0.7499999999999999,39.25999999999999] | [-0.7499999999999999,-10.753125,-39.25999999999999] |
| P24 | p20 | [-0.7499999999999999,-39.25999999999999] | [-0.7499999999999999,-10.753125,39.25999999999999] |

**Curves and connectivity**

| Curve ID | Type | Geometry | Construction |
| --- | --- | --- | --- |
| a1 | arc | center: "a1.center"; center_at: [-0.010000552835662757,-39.26000055283566]; end: "p2"; end_at: [-0.010000000000000009,-40.0]; radius: 0.7399994471645437; start: "p1"; start_at: [-0.7499999999999999,-39.25999999999999] | false |
| l1 | line | P5 → P6 | false |
| a2 | arc | center: "a2.center"; center_at: [0.010000552835662868,-39.26000055283566]; end: "p7"; end_at: [0.7499999999999999,-39.25999999999999]; radius: 0.7399994471645432; start: "p6"; start_at: [0.010000000000000009,-40.0] | false |
| l2 | line | P11 → P12 | false |
| a3 | arc | center: "a3.center"; center_at: [0.010000552835638443,39.26000055283564]; end: "p12"; end_at: [0.010000000000000009,40.0]; radius: 0.7399994471645679; start: "p11"; start_at: [0.7499999999999999,39.25999999999999] | false |
| l3 | line | P17 → P18 | false |
| a4 | arc | center: "a4.center"; center_at: [-0.010000552835638665,39.26000055283564]; end: "p17"; end_at: [-0.7499999999999999,39.25999999999999]; radius: 0.7399994471645646; start: "p16"; start_at: [-0.010000000000000009,40.0] | false |
| l4 | line | P23 → P24 | false |

Solver: solved; remaining DOF: 0.
Captured profiles: 1.

**Constraints**

| Type | Native definition |
| --- | --- |
| point_on_curve | {"c":0,"id":"k1","name":"Coincident","p":3} |
| point_on_curve | {"c":2,"id":"k2","name":"Coincident","p":9} |
| point_on_curve | {"c":4,"id":"k3","name":"Coincident","p":15} |
| point_on_curve | {"c":6,"id":"k4","name":"Coincident","p":21} |


### Step 54 — feature 56: Extrude21

Extrude sketch 55 — join, 0.263125 mm, positive.

State: **active**.

| Property | Captured value |
| --- | --- |
| Component ID | 1 |
| Extent / Convention | total_distance |
| Extent / Direction | positive |
| Extent / Distance expression | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm |
| Operation | join |
| Profiles / Type | all |
| Source sketch ID | 55 |
| Target bodies | ["Hub75FrameCouplerMiddle"] |

**Feature inputs — expressions and evaluated values**

| Input | Parameter | Expression | Evaluated value | Unit |
| --- | --- | --- | --- | --- |
| Distance | d66 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm |

## Explicit construction references

Typed references only; shared body names and adjacent operations are not proof of dependency.

| Consumer feature | Referenced feature | Native field |
| ---: | ---: | --- |
| 4 | 3 | sketch |
| 6 | 5 | sketch |
| 8 | 7 | sketch |
| 10 | 9 | sketch |
| 12 | 11 | sketch |
| 26 | 25 | sketch |
| 28 | 27 | sketch |
| 30 | 29 | sketch |
| 32 | 31 | sketch |
| 34 | 33 | sketch |
| 36 | 35 | sketch |
| 38 | 37 | sketch |
| 40 | 39 | sketch |
| 42 | 41 | sketch |
| 44 | 43 | sketch |
| 46 | 45 | sketch |
| 48 | 47 | sketch |
| 50 | 49 | sketch |
| 52 | 51 | sketch |
| 54 | 53 | sketch |
| 56 | 55 | sketch |


## Parameters

| Name | Expression | Value | Unit | Uses |
| --- | --- | --- | --- | --- |
| mid_size | 80 mm | 80.0 | mm |  |
| mid_wall | 4 mm | 4.0 | mm |  |
| mid_base | 3 mm | 3.0 | mm |  |
| mid_guide | 6 mm | 6.0 | mm |  |
| d1 | -(mid_size - (mid_size) + 14.5 mm) | -14.5 | mm | mid_size |
| d2 | mid_base | 3.0 | mm | mid_base |
| d3 | (-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm | -14.55 | mm | mid_size |
| d4 | mid_guide + 0.05 mm | 6.05 | mm | mid_guide |
| d5 | (-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm | -14.55 | mm | mid_size |
| d6 | mid_guide + 0.05 mm | 6.05 | mm | mid_guide |
| d7 | (-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm | -14.55 | mm | mid_size |
| d8 | mid_guide + 0.05 mm | 6.05 | mm | mid_guide |
| d9 | (-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm | -14.55 | mm | mid_size |
| d10 | mid_guide + 0.05 mm | 6.05 | mm | mid_guide |
| d11 | (((mid_size - (mid_size) + 7 mm) + (mid_size - (mid_size) + 0.45 mm)) * 2) / 2 | 7.45 | mm | mid_size |
| d12 | mid_guide + 0.1 mm | 6.1 | mm | mid_guide |
| d13 | (((mid_size - (mid_size) + 7 mm) + (mid_size - (mid_size) + 0.45 mm)) * 2) / 2 | 7.45 | mm | mid_size |
| d14 | mid_guide + 0.1 mm | 6.1 | mm | mid_guide |
| d15 | (mid_size - (mid_size) + 3.4 mm) / 2 | 1.7 | mm | mid_size |
| d16 | mid_base + 0.2 mm | 3.2 | mm | mid_base |
| d17 | (mid_size - (mid_size) + 3.4 mm + 0.8 mm) / 2 | 2.1 | mm | mid_size |
| d18 | 0.2 | 0.2 | mm |  |
| d19 | (((mid_size - (mid_size) + 4.25 mm) + (mid_size - (mid_size) + 0.45 mm)) * 2) / 2 | 4.7 | mm | mid_size |
| d20 | mid_size - (mid_size) + 0.9 mm | 0.9 | mm | mid_size |
| d21 | (mid_size - (mid_size) + 3.4 mm) / 2 | 1.7 | mm | mid_size |
| d22 | mid_base + 0.2 mm | 3.2 | mm | mid_base |
| d23 | (mid_size - (mid_size) + 3.4 mm + 0.8 mm) / 2 | 2.1 | mm | mid_size |
| d24 | 0.2 | 0.2 | mm |  |
| d25 | (((mid_size - (mid_size) + 4.25 mm) + (mid_size - (mid_size) + 0.45 mm)) * 2) / 2 | 4.7 | mm | mid_size |
| d26 | mid_size - (mid_size) + 0.9 mm | 0.9 | mm | mid_size |
| d27 | ((mid_size - (mid_size) + 4.7 mm) * 2) / 2 | 4.7 | mm | mid_size |
| d28 | mid_size - (mid_size) + 2.4 mm | 2.4 | mm | mid_size |
| d29 | ((mid_size - (mid_size) + 1.05 mm) * 2) / 2 | 1.05 | mm | mid_size |
| d30 | mid_size - (mid_size) + 2 mm | 2.0 | mm | mid_size |
| d31 | ((mid_size - (mid_size) + 4.7 mm) * 2) / 2 | 4.7 | mm | mid_size |
| d32 | mid_size - (mid_size) + 2.4 mm | 2.4 | mm | mid_size |
| d33 | ((mid_size - (mid_size) + 1.05 mm) * 2) / 2 | 1.05 | mm | mid_size |
| d34 | mid_size - (mid_size) + 2 mm | 2.0 | mm | mid_size |
| d35 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 0) | -14.55 | mm | mid_size |
| d36 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm | mid_size |
| d37 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 1) | -14.296875 | mm | mid_size |
| d38 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm | mid_size |
| d39 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 2) | -14.04375 | mm | mid_size |
| d40 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm | mid_size |
| d41 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 3) | -13.790625 | mm | mid_size |
| d42 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm | mid_size |
| d43 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 4) | -13.5375 | mm | mid_size |
| d44 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm | mid_size |
| d45 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 5) | -13.284375 | mm | mid_size |
| d46 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm | mid_size |
| d47 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 6) | -13.03125 | mm | mid_size |
| d48 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm | mid_size |
| d49 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 7) | -12.778125 | mm | mid_size |
| d50 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm | mid_size |
| d51 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 8) | -12.525 | mm | mid_size |
| d52 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm | mid_size |
| d53 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 9) | -12.271875 | mm | mid_size |
| d54 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm | mid_size |
| d55 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 10) | -12.01875 | mm | mid_size |
| d56 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm | mid_size |
| d57 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 11) | -11.765625 | mm | mid_size |
| d58 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm | mid_size |
| d59 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 12) | -11.5125 | mm | mid_size |
| d60 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm | mid_size |
| d61 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 13) | -11.259375 | mm | mid_size |
| d62 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm | mid_size |
| d63 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 14) | -11.00625 | mm | mid_size |
| d64 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm | mid_size |
| d65 | ((-(mid_size - (mid_size) + 14.5 mm)) - 0.05 mm) + (((mid_size - (mid_size) + 4 mm + 0.05 mm) / 16) * 15) | -10.753125 | mm | mid_size |
| d66 | (mid_size - (mid_size) + 4 mm + 0.05 mm) / 16 + 0.01 mm | 0.263125 | mm | mid_size |

## Bodies

| Name | Volume (mm³) | Faces |
| --- | --- | --- |
| Hub75FrameCouplerMiddle | 17806.96406607942 | 206 |

## Sketches

| ID | Name | DOF | Status |
| --- | --- | --- | --- |
| 3 | d1_Hub75FrameCouplerMiddle__Middle base profile | 0 | solved |
| 5 | d1_Hub75FrameCouplerMiddle__Middle guide profile 1 | 0 | solved |
| 7 | d1_Hub75FrameCouplerMiddle__Middle guide profile 2 | 0 | solved |
| 9 | d1_Hub75FrameCouplerMiddle__Middle guide profile 3 | 0 | solved |
| 11 | d1_Hub75FrameCouplerMiddle__Middle guide profile 4 | 0 | solved |
| 25 | d1_Hub75FrameCouplerMiddle__middle seam guide slice 1 | 0 | solved |
| 27 | d1_Hub75FrameCouplerMiddle__middle seam guide slice 2 | 0 | solved |
| 29 | d1_Hub75FrameCouplerMiddle__middle seam guide slice 3 | 0 | solved |
| 31 | d1_Hub75FrameCouplerMiddle__middle seam guide slice 4 | 0 | solved |
| 33 | d1_Hub75FrameCouplerMiddle__middle seam guide slice 5 | 0 | solved |
| 35 | d1_Hub75FrameCouplerMiddle__middle seam guide slice 6 | 0 | solved |
| 37 | d1_Hub75FrameCouplerMiddle__middle seam guide slice 7 | 0 | solved |
| 39 | d1_Hub75FrameCouplerMiddle__middle seam guide slice 8 | 0 | solved |
| 41 | d1_Hub75FrameCouplerMiddle__middle seam guide slice 9 | 0 | solved |
| 43 | d1_Hub75FrameCouplerMiddle__middle seam guide slice 10 | 0 | solved |
| 45 | d1_Hub75FrameCouplerMiddle__middle seam guide slice 11 | 0 | solved |
| 47 | d1_Hub75FrameCouplerMiddle__middle seam guide slice 12 | 0 | solved |
| 49 | d1_Hub75FrameCouplerMiddle__middle seam guide slice 13 | 0 | solved |
| 51 | d1_Hub75FrameCouplerMiddle__middle seam guide slice 14 | 0 | solved |
| 53 | d1_Hub75FrameCouplerMiddle__middle seam guide slice 15 | 0 | solved |
| 55 | d1_Hub75FrameCouplerMiddle__middle seam guide slice 16 | 0 | solved |

## Component definitions

| ID | Name | Owned bodies |
| --- | --- | --- |
| 0 | model |  |
| 1 | Hub75FrameCouplerMiddle | Hub75FrameCouplerMiddle |

## Occurrence paths

| Path (IDs) | Component ID | Name | World origin (mm) |
| --- | --- | --- | --- |
| 2 | 1 | Hub75FrameCouplerMiddle:1 | [0.0, 0.0, 0.0] |

World transforms are derived by composing the native local placement matrices; see assembly.json.

## Repeated design structures

Observed geometric similarities are candidates for shared parameters or patterns, not recovered design intent.

- CylinderFeature: 2 similar operations (feature IDs: 13, 14).
  - Shared-value candidate: Height = 6.1 mm (2 parameter IDs).
  - Shared-value candidate: Radius = 7.45 mm (2 parameter IDs).
- CylinderFeature: 2 similar operations (feature IDs: 15, 18).
  - Shared-value candidate: Height = 3.2 mm (2 parameter IDs).
  - Shared-value candidate: Radius = 1.7 mm (2 parameter IDs).
- CylinderFeature: 2 similar operations (feature IDs: 16, 19).
  - Shared-value candidate: Height = 0.2 mm (2 parameter IDs).
  - Shared-value candidate: Radius = 2.1 mm (2 parameter IDs).
- CylinderFeature: 2 similar operations (feature IDs: 17, 20).
  - Shared-value candidate: Height = 0.9 mm (2 parameter IDs).
  - Shared-value candidate: Radius = 4.7 mm (2 parameter IDs).
- CylinderFeature: 2 similar operations (feature IDs: 21, 23).
  - Shared-value candidate: Height = 2.4 mm (2 parameter IDs).
  - Shared-value candidate: Radius = 4.7 mm (2 parameter IDs).
- CylinderFeature: 2 similar operations (feature IDs: 22, 24).
  - Shared-value candidate: Height = 2 mm (2 parameter IDs).
  - Shared-value candidate: Radius = 1.05 mm (2 parameter IDs).

Skipped eligible operations: 1.
Measured candidate families only; no inferred intent or geometry equivalence. Axis-aligned runs only; rotations, shape reflection and arbitrary direction patterns are not recognized.


## Native pattern evidence

No recognized native pattern evidence in the captured scope.

## Modeling hints

- **Cylinder9:** the joined piece doesn't touch `Hub75FrameCouplerMiddle`, so `Hub75FrameCouplerMiddle` is now in 2 separate pieces (New Body makes it a body of its own) (response indexes [1, 22])
- **Cylinder11:** the joined piece doesn't touch `Hub75FrameCouplerMiddle`, so `Hub75FrameCouplerMiddle` is now in 3 separate pieces (New Body makes it a body of its own) (response indexes [1, 24])

## Scope

Raw evidence is in the capture response files. Response indexes are zero-based global indexes; snapshot.json coverage.evidence_files maps each index to its file and local index. Feature details not requested are unknown. This report does not reconstruct user actions or verify geometric equivalence.
