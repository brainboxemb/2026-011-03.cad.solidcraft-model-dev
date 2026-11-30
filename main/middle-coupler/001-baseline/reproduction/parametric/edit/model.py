"""Review candidate: shared cylinder diameters; original design intent is not recovered."""
from scpf import Sketch, Polygon2D, Cylinder, Cone, Anchor, Axis, Hole, CountersinkHole

class Reconstructed:
    f3_offset = -14.5
    f4_distance = 3.0
    f5_offset = -14.55
    f6_distance = 6.05
    f7_offset = -14.55
    f8_distance = 6.05
    f9_offset = -14.55
    f10_distance = 6.05
    f11_offset = -14.55
    f12_distance = 6.05
    cut_13_14_diameter = 14.9
    f13_height = 6.1
    f14_height = 6.1
    cut_15_18_diameter = 3.5
    f15_height = 3.2
    cut_16_19_diameter = 4.2
    f16_height = 0.2
    cut_17_20_diameter = 9.4
    f17_height = 0.9
    f18_height = 3.2
    f19_height = 0.2
    f20_height = 0.9
    f21_radius = 9.4
    f21_height = 2.4
    f22_radius = 2.1
    f22_height = 2.0
    f23_radius = 9.4
    f23_height = 2.4
    f24_radius = 2.1
    f24_height = 2.0

    def build(self):
        # Native feature 3: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__Middle base profile', plane='XZ', offset=self.f3_offset) as s3:
            profile = s3.profile(start=(-16.8766, -34.0))
            profile.arc_center_to((-10.8766, -40.0), center=(-10.8766, -34.0), clockwise=False)
            profile.line_to((10.8766, -40.0))
            profile.arc_center_to((16.8766, -34.0), center=(10.8766, -34.0), clockwise=False)
            profile.line_to((16.8766, -24.240939999999995))
            profile.arc_center_to((26.8766, -14.240939999999995), center=(26.8766, -24.240940000000002), clockwise=True)
            profile.line_to((34.0, -14.240939999999995))
            profile.arc_center_to((40.0, -8.240939999999995), center=(34.0, -8.24094), clockwise=False)
            profile.line_to((40.0, 8.240939999999995))
            profile.arc_center_to((34.0, 14.240939999999995), center=(34.0, 8.24094), clockwise=False)
            profile.line_to((26.8766, 14.240939999999995))
            profile.arc_center_to((16.8766, 24.240939999999995), center=(26.8766, 24.240940000000002), clockwise=True)
            profile.line_to((16.8766, 34.0))
            profile.arc_center_to((10.8766, 40.0), center=(10.8766, 34.0), clockwise=False)
            profile.line_to((-10.8766, 40.0))
            profile.arc_center_to((-16.8766, 34.0), center=(-10.8766, 34.0), clockwise=False)
            profile.line_to((-16.8766, 24.240939999999995))
            profile.arc_center_to((-26.8766, 14.240939999999995), center=(-26.8766, 24.240940000000002), clockwise=True)
            profile.line_to((-34.0, 14.240939999999995))
            profile.arc_center_to((-40.0, 8.240939999999995), center=(-34.0, 8.24094), clockwise=False)
            profile.line_to((-40.0, -8.240939999999995))
            profile.arc_center_to((-34.0, -14.240939999999995), center=(-34.0, -8.24094), clockwise=False)
            profile.line_to((-26.8766, -14.240939999999995))
            profile.arc_center_to((-16.8766, -24.240939999999995), center=(-26.8766, -24.240940000000002), clockwise=True)
            profile.line_to((-16.8766, -34.0))
            profile.close()
        # Native feature 4: ExtrudeFeature
        body = s3.extrude(-self.f4_distance, sym=False)
        # Native feature 5: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__Middle guide profile 1', plane='XZ', offset=self.f5_offset) as s5:
            profile = s5.profile(start=(-37.77123616632825, 12.907606666666652))
            profile.arc_center_to((-36.82842712474619, 10.240939999999995), center=(-36.82842712474619, 11.74094), clockwise=False)
            profile.line_to((-17.61722, 10.240939999999995))
            profile.arc_center_to((-12.8766, 14.981560000000002), center=(-17.61722, 14.98156), clockwise=False)
            profile.line_to((-12.8766, 36.828427124746185))
            profile.arc_center_to((-15.543266666666668, 37.77123616632825), center=(-14.3766, 36.82842712474619), clockwise=False)
            profile.arc_center_to((-16.8766, 34.0), center=(-10.8766, 34.0), clockwise=False)
            profile.line_to((-16.8766, 24.240939999999995))
            profile.arc_center_to((-26.8766, 14.240939999999995), center=(-26.8766, 24.240940000000002), clockwise=True)
            profile.line_to((-34.0, 14.240939999999995))
            profile.arc_center_to((-37.77123616632825, 12.907606666666652), center=(-34.0, 8.24094), clockwise=False)
            profile.close()
        # Native feature 6: ExtrudeFeature
        body = body + s5.extrude(self.f6_distance, sym=False)
        # Native feature 7: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__Middle guide profile 2', plane='XZ', offset=self.f7_offset) as s7:
            profile = s7.profile(start=(-36.82842712474619, -10.240939999999995))
            profile.arc_center_to((-37.77123616632825, -12.907606666666652), center=(-36.82842712474619, -11.74094), clockwise=False)
            profile.arc_center_to((-34.0, -14.240939999999995), center=(-34.0, -8.24094), clockwise=False)
            profile.line_to((-26.8766, -14.240939999999995))
            profile.arc_center_to((-16.8766, -24.240939999999995), center=(-26.8766, -24.240940000000002), clockwise=True)
            profile.line_to((-16.8766, -34.0))
            profile.arc_center_to((-15.543266666666668, -37.771236166328265), center=(-10.8766, -34.0), clockwise=False)
            profile.arc_center_to((-12.8766, -36.828427124746185), center=(-14.3766, -36.82842712474619), clockwise=False)
            profile.line_to((-12.8766, -14.981560000000002))
            profile.arc_center_to((-17.61722, -10.240939999999995), center=(-17.61722, -14.98156), clockwise=False)
            profile.line_to((-36.82842712474619, -10.240939999999995))
            profile.close()
        # Native feature 8: ExtrudeFeature
        body = body + s7.extrude(self.f8_distance, sym=False)
        # Native feature 9: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__Middle guide profile 3', plane='XZ', offset=self.f9_offset) as s9:
            profile = s9.profile(start=(36.82842712474619, 10.240939999999995))
            profile.arc_center_to((37.77123616632825, 12.907606666666652), center=(36.82842712474619, 11.74094), clockwise=False)
            profile.arc_center_to((34.0, 14.240939999999995), center=(34.0, 8.24094), clockwise=False)
            profile.line_to((26.8766, 14.240939999999995))
            profile.arc_center_to((16.8766, 24.240939999999995), center=(26.8766, 24.240940000000002), clockwise=True)
            profile.line_to((16.8766, 34.0))
            profile.arc_center_to((15.543266666666668, 37.77123616632825), center=(10.8766, 34.0), clockwise=False)
            profile.arc_center_to((12.8766, 36.828427124746185), center=(14.3766, 36.82842712474619), clockwise=False)
            profile.line_to((12.8766, 14.981560000000002))
            profile.arc_center_to((17.61722, 10.240939999999995), center=(17.61722, 14.98156), clockwise=False)
            profile.line_to((36.82842712474619, 10.240939999999995))
            profile.close()
        # Native feature 10: ExtrudeFeature
        body = body + s9.extrude(self.f10_distance, sym=False)
        # Native feature 11: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__Middle guide profile 4', plane='XZ', offset=self.f11_offset) as s11:
            profile = s11.profile(start=(37.77123616632825, -12.907606666666652))
            profile.arc_center_to((36.82842712474619, -10.240939999999995), center=(36.82842712474619, -11.74094), clockwise=False)
            profile.line_to((17.61722, -10.240939999999995))
            profile.arc_center_to((12.8766, -14.981560000000002), center=(17.61722, -14.98156), clockwise=False)
            profile.line_to((12.8766, -36.828427124746185))
            profile.arc_center_to((15.543266666666668, -37.771236166328265), center=(14.3766, -36.82842712474619), clockwise=False)
            profile.arc_center_to((16.8766, -34.0), center=(10.8766, -34.0), clockwise=False)
            profile.line_to((16.8766, -24.240939999999995))
            profile.arc_center_to((26.8766, -14.240939999999995), center=(26.8766, -24.240940000000002), clockwise=True)
            profile.line_to((34.0, -14.240939999999995))
            profile.arc_center_to((37.77123616632825, -12.907606666666652), center=(34.0, -8.24094), clockwise=False)
            profile.close()
        # Native feature 12: ExtrudeFeature
        body = body + s11.extrude(self.f12_distance, sym=False)
        # Native feature 13: CylinderFeature
        f13 = Cylinder(d=self.cut_13_14_diameter, h=self.f13_height, axis=Axis.Y).at(-8.0, -14.55, 11.0, anchor=Anchor.FRONT)
        body = body - f13
        # Native feature 14: CylinderFeature
        f14 = Cylinder(d=self.cut_13_14_diameter, h=self.f14_height, axis=Axis.Y).at(8.0, -14.55, -11.0, anchor=Anchor.FRONT)
        body = body - f14
        # Native feature 15: CylinderFeature
        f15 = Cylinder(d=self.cut_15_18_diameter, h=self.f15_height, axis=Axis.Y).at(-8.0, -17.6, 0.0, anchor=Anchor.FRONT)
        body = body - f15
        # Native feature 16: CylinderFeature
        f16 = Cylinder(d=self.cut_16_19_diameter, h=self.f16_height, axis=Axis.Y).at(-8.0, -17.5, 0.0, anchor=Anchor.FRONT)
        body = body - f16
        # Native feature 17: CylinderFeature
        f17 = Cylinder(d=self.cut_17_20_diameter, h=self.f17_height, axis=Axis.Y).at(-8.0, -15.399999999999999, 0.0, anchor=Anchor.FRONT)
        body = body - f17
        # Native feature 18: CylinderFeature
        f18 = Cylinder(d=self.cut_15_18_diameter, h=self.f18_height, axis=Axis.Y).at(8.0, -17.6, 0.0, anchor=Anchor.FRONT)
        body = body - f18
        # Native feature 19: CylinderFeature
        f19 = Cylinder(d=self.cut_16_19_diameter, h=self.f19_height, axis=Axis.Y).at(8.0, -17.5, 0.0, anchor=Anchor.FRONT)
        body = body - f19
        # Native feature 20: CylinderFeature
        f20 = Cylinder(d=self.cut_17_20_diameter, h=self.f20_height, axis=Axis.Y).at(8.0, -15.399999999999999, 0.0, anchor=Anchor.FRONT)
        body = body - f20
        # Native feature 21: CylinderFeature
        f21 = Cylinder(d=self.f21_radius, h=self.f21_height, axis=Axis.Y).at(-8.0, -14.5, 11.0, anchor=Anchor.FRONT)
        body = body + f21
        # Native feature 22: CylinderFeature
        f22 = Cylinder(d=self.f22_radius, h=self.f22_height, axis=Axis.Y).at(-8.0, -12.1, 11.0, anchor=Anchor.FRONT)
        body = body + f22
        # Native feature 23: CylinderFeature
        f23 = Cylinder(d=self.f23_radius, h=self.f23_height, axis=Axis.Y).at(8.0, -14.5, -11.0, anchor=Anchor.FRONT)
        body = body + f23
        # Native feature 24: CylinderFeature
        f24 = Cylinder(d=self.f24_radius, h=self.f24_height, axis=Axis.Y).at(8.0, -12.1, -11.0, anchor=Anchor.FRONT)
        body = body + f24
        # Native features 25–56: measured progressive profiles
        for slice_index in range(16):
            with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice ' + str(slice_index + 1), plane='XZ', offset=-14.55 + 0.253125 * slice_index) as section:
                profile = section.profile(start=(-1.125 + 0.025 * slice_index, -39.01625 - 0.01625 * slice_index))
                profile.arc_through_to((-0.14125 + 0.00875 * slice_index, -40.0), through=(-0.83686651125 + 0.02024048875 * slice_index, -39.71186651125 - 0.00475951125 * slice_index))
                profile.line_to((0.14125 - 0.00875 * slice_index, -40.0))
                profile.arc_through_to((1.125 - 0.025 * slice_index, -39.01625 - 0.01625 * slice_index), through=(0.83686651125 - 0.02024048875 * slice_index, -39.71186651125 - 0.00475951125 * slice_index))
                profile.line_to((1.125 - 0.025 * slice_index, 39.01625 + 0.01625 * slice_index))
                profile.arc_through_to((0.14125 - 0.00875 * slice_index, 40.0), through=(0.83686651125 - 0.02024048875 * slice_index, 39.71186651125 + 0.00475951125 * slice_index))
                profile.line_to((-0.14125 + 0.00875 * slice_index, 40.0))
                profile.arc_through_to((-1.125 + 0.025 * slice_index, 39.01625 + 0.01625 * slice_index), through=(-0.83686651125 + 0.02024048875 * slice_index, 39.71186651125 + 0.00475951125 * slice_index))
                profile.line_to((-1.125 + 0.025 * slice_index, -39.01625 - 0.01625 * slice_index))
                profile.close()
            body = body + section.extrude(0.263125, sym=False)
        return body

Reconstructed()
