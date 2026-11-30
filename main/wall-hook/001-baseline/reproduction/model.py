"""Generated from native evidence; independent editable feature values, not recovered design intent."""
from scpf import Sketch, Polygon2D, Cylinder, Cone, Anchor, Axis, Hole, CountersinkHole

class Reconstructed:
    f4_distance = 15.0
    f5_radius = 2.0
    f7_distance = 15.0
    f8_radius = 2.0
    f9_radius = 8.0
    f9_height = 26.0
    f10_distance = 1.5
    f11_diameter = 4.2
    f11_depth = 6.0
    f11_countersink_diameter = 6.2
    f11_countersink_angle = 90.0
    f12_diameter = 4.2
    f12_depth = 6.0
    f12_countersink_diameter = 4.8
    f12_countersink_angle = 90.0
    f13_diameter = 4.2
    f13_depth = 6.0
    f13_countersink_diameter = 6.2
    f13_countersink_angle = 90.0
    f14_diameter = 4.2
    f14_depth = 6.0
    f14_countersink_diameter = 4.8
    f14_countersink_angle = 90.0

    def build(self):
        # Native feature 3: Sketch
        with Sketch(name='d1_WallHook__Sharp hook side profile', plane='XZ') as s3:
            s3.add(Polygon2D([(0.0, 0.0), (6.0, -0.0), (32.0, -26.0), (32.0, -42.0), (26.0, -42.0), (26.0, -32.0), (6.0, -32.0), (6.0, -57.0), (0.0, -57.0)], plane='XZ'))
        # Native feature 4: ExtrudeFeature
        body = s3.extrude(self.f4_distance, sym=True)
        # Native feature 5: FilletFeature
        body = body.fillet(self.f5_radius, edges=[(0.0, 0.0, 0.0), (6.0, 0.0, 0.0), (32.0, 0.0, 26.0), (32.0, 0.0, 42.0), (26.0, 0.0, 42.0), (26.0, 0.0, 32.0), (6.0, 0.0, 32.0), (6.0, 0.0, 57.0), (0.0, 0.0, 57.0)])
        # Native feature 6: Sketch
        with Sketch(name='d1_WallHook__Sharp triangular gusset window', plane='XZ') as s6:
            s6.add(Polygon2D([(6.0, -8.485281374238571), (23.51471862576143, -26.0), (6.0, -26.0)], plane='XZ'))
        # Native feature 7: ExtrudeFeature
        body = body - s6.extrude(self.f7_distance, sym=True)
        # Native feature 8: FilletFeature
        body = body.fillet(self.f8_radius, edges=[(6.0, 0.0, 8.485281374238571), (23.51471862576143, 0.0, 26.0), (6.0, 0.0, 26.0)])
        # Native feature 9: CylinderFeature
        f9 = Cylinder(d=self.f9_radius, h=self.f9_height, axis=Axis.X).at(6.0, 0.0, 17.0, anchor=Anchor.LEFT)
        body = body - f9
        # Native feature 10: ChamferFeature
        body = body.chamfer(self.f10_distance, edges=[(20.53405056603781, -7.5, 24.76536686473018), (6.585786437626903, -7.5, 25.414213562373096), (7.23463313526982, -7.5, 11.465949433962187), (25.414213562373096, -7.5, 32.58578643762691), (6.585786437626907, -7.5, 32.58578643762691), (6.0, -7.5, 44.5), (5.4142135623731, -7.5, 56.4142135623731), (3.0, -7.5, 57.0), (0.5857864376269004, -7.5, 56.4142135623731), (0.0, -7.5, 28.5), (0.585786437626905, -7.5, 0.5857864376269051), (3.585786437626905, -7.5, 0.0), (5.936939739983989, -7.500000000000001, 0.15224093497742663), (19.0, -7.5, 13.0), (31.847759065022572, -7.500000000000001, 26.063060260016012), (32.0, -7.5, 33.41421356237309), (31.414213562373092, -7.5, 41.41421356237309), (29.0, -7.5, 42.0), (26.58578643762691, -7.5, 41.41421356237309), (26.0, -7.5, 37.0), (16.0, -7.5, 32.0), (13.343145750507619, -7.5, 26.0), (14.757359312880716, -7.5, 17.242640687119287), (6.0, -7.5, 18.656854249492383), (20.53405056603781, 7.5, 24.76536686473018), (6.585786437626903, 7.5, 25.414213562373096), (7.23463313526982, 7.499999999999998, 11.465949433962187), (25.414213562373096, 7.5, 32.58578643762691), (6.585786437626907, 7.5, 32.58578643762691), (16.0, 7.5, 32.0), (26.0, 7.5, 37.0), (26.58578643762691, 7.5, 41.41421356237309), (29.0, 7.5, 42.0), (31.414213562373092, 7.5, 41.41421356237309), (32.0, 7.5, 33.41421356237309), (31.847759065022572, 7.499999999999999, 26.063060260016012), (19.0, 7.5, 13.0), (5.936939739983989, 7.500000000000001, 0.15224093497742708), (3.585786437626905, 7.5, 0.0), (0.585786437626905, 7.5, 0.585786437626905), (0.0, 7.5, 28.5), (0.5857864376269004, 7.5, 56.4142135623731), (3.0, 7.5, 57.0), (5.4142135623731, 7.5, 56.4142135623731), (6.0, 7.5, 44.5), (6.0, 7.5, 18.656854249492383), (14.757359312880716, 7.5, 17.242640687119287), (13.343145750507619, 7.5, 26.0)])
        # Native feature 11: HoleFeature
        body = body - CountersinkHole(d=self.f11_diameter, depth=self.f11_depth, direction=(-1.0, 0.0, 0.0), countersink_d=self.f11_countersink_diameter, countersink_angle=self.f11_countersink_angle).at(6.0, 0.0, 47.0)
        # Native feature 12: HoleFeature
        body = body - CountersinkHole(d=self.f12_diameter, depth=self.f12_depth, direction=(1.0, 0.0, 0.0), countersink_d=self.f12_countersink_diameter, countersink_angle=self.f12_countersink_angle).at(0.0, 0.0, 47.0)
        # Native feature 13: HoleFeature
        body = body - CountersinkHole(d=self.f13_diameter, depth=self.f13_depth, direction=(-1.0, 0.0, 0.0), countersink_d=self.f13_countersink_diameter, countersink_angle=self.f13_countersink_angle).at(6.0, 0.0, 17.0)
        # Native feature 14: HoleFeature
        body = body - CountersinkHole(d=self.f14_diameter, depth=self.f14_depth, direction=(1.0, 0.0, 0.0), countersink_d=self.f14_countersink_diameter, countersink_angle=self.f14_countersink_angle).at(0.0, 0.0, 17.0)
        return body

Reconstructed()
