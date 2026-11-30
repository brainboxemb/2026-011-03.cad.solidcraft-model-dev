"""Generated from native evidence; independent editable feature values, not recovered design intent."""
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
    f13_radius = 14.9
    f13_height = 6.1
    f14_radius = 14.9
    f14_height = 6.1
    f15_radius = 3.4
    f15_height = 3.2
    f16_radius = 4.2
    f16_height = 0.2
    f17_radius = 9.4
    f17_height = 0.9
    f18_radius = 3.4
    f18_height = 3.2
    f19_radius = 4.2
    f19_height = 0.2
    f20_radius = 9.4
    f20_height = 0.9
    f21_radius = 9.4
    f21_height = 2.4
    f22_radius = 2.1
    f22_height = 2.0
    f23_radius = 9.4
    f23_height = 2.4
    f24_radius = 2.1
    f24_height = 2.0
    f25_offset = -14.55
    f26_distance = 0.263125
    f27_offset = -14.296875
    f28_distance = 0.263125
    f29_offset = -14.043750000000001
    f30_distance = 0.263125
    f31_offset = -13.790625
    f32_distance = 0.263125
    f33_offset = -13.537500000000001
    f34_distance = 0.263125
    f35_offset = -13.284375
    f36_distance = 0.263125
    f37_offset = -13.03125
    f38_distance = 0.263125
    f39_offset = -12.778125000000001
    f40_distance = 0.263125
    f41_offset = -12.525
    f42_distance = 0.263125
    f43_offset = -12.271875000000001
    f44_distance = 0.263125
    f45_offset = -12.01875
    f46_distance = 0.263125
    f47_offset = -11.765625
    f48_distance = 0.263125
    f49_offset = -11.512500000000001
    f50_distance = 0.263125
    f51_offset = -11.259375
    f52_distance = 0.263125
    f53_offset = -11.006250000000001
    f54_distance = 0.263125
    f55_offset = -10.753125
    f56_distance = 0.263125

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
        f13 = Cylinder(d=self.f13_radius, h=self.f13_height, axis=Axis.Y).at(-8.0, -14.55, 11.0, anchor=Anchor.FRONT)
        body = body - f13
        # Native feature 14: CylinderFeature
        f14 = Cylinder(d=self.f14_radius, h=self.f14_height, axis=Axis.Y).at(8.0, -14.55, -11.0, anchor=Anchor.FRONT)
        body = body - f14
        # Native feature 15: CylinderFeature
        f15 = Cylinder(d=self.f15_radius, h=self.f15_height, axis=Axis.Y).at(-8.0, -17.6, 0.0, anchor=Anchor.FRONT)
        body = body - f15
        # Native feature 16: CylinderFeature
        f16 = Cylinder(d=self.f16_radius, h=self.f16_height, axis=Axis.Y).at(-8.0, -17.5, 0.0, anchor=Anchor.FRONT)
        body = body - f16
        # Native feature 17: CylinderFeature
        f17 = Cylinder(d=self.f17_radius, h=self.f17_height, axis=Axis.Y).at(-8.0, -15.399999999999999, 0.0, anchor=Anchor.FRONT)
        body = body - f17
        # Native feature 18: CylinderFeature
        f18 = Cylinder(d=self.f18_radius, h=self.f18_height, axis=Axis.Y).at(8.0, -17.6, 0.0, anchor=Anchor.FRONT)
        body = body - f18
        # Native feature 19: CylinderFeature
        f19 = Cylinder(d=self.f19_radius, h=self.f19_height, axis=Axis.Y).at(8.0, -17.5, 0.0, anchor=Anchor.FRONT)
        body = body - f19
        # Native feature 20: CylinderFeature
        f20 = Cylinder(d=self.f20_radius, h=self.f20_height, axis=Axis.Y).at(8.0, -15.399999999999999, 0.0, anchor=Anchor.FRONT)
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
        # Native feature 25: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice 1', plane='XZ', offset=self.f25_offset) as s25:
            profile = s25.profile(start=(-1.125, -39.01625))
            profile.arc_through_to((-0.14124999999999993, -40.0), through=(-0.8368665112499999, -39.71186651125001))
            profile.line_to((0.14124999999999993, -40.0))
            profile.arc_through_to((1.125, -39.01625), through=(0.8368665112499999, -39.71186651125001))
            profile.line_to((1.125, 39.01625))
            profile.arc_through_to((0.14124999999999993, 40.0), through=(0.8368665112499999, 39.71186651125001))
            profile.line_to((-0.14124999999999993, 40.0))
            profile.arc_through_to((-1.125, 39.01625), through=(-0.8368665112499999, 39.71186651125001))
            profile.line_to((-1.125, -39.01625))
            profile.close()
        # Native feature 26: ExtrudeFeature
        body = body + s25.extrude(self.f26_distance, sym=False)
        # Native feature 27: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice 2', plane='XZ', offset=self.f27_offset) as s27:
            profile = s27.profile(start=(-1.0999999999999999, -39.0325))
            profile.arc_through_to((-0.13249999999999992, -40.0), through=(-0.8166260224999998, -39.71662602250001))
            profile.line_to((0.13249999999999992, -40.0))
            profile.arc_through_to((1.0999999999999999, -39.0325), through=(0.8166260224999998, -39.71662602250001))
            profile.line_to((1.0999999999999999, 39.0325))
            profile.arc_through_to((0.13249999999999992, 40.0), through=(0.8166260224999998, 39.71662602250001))
            profile.line_to((-0.13249999999999992, 40.0))
            profile.arc_through_to((-1.0999999999999999, 39.0325), through=(-0.8166260224999998, 39.71662602250001))
            profile.line_to((-1.0999999999999999, -39.0325))
            profile.close()
        # Native feature 28: ExtrudeFeature
        body = body + s27.extrude(self.f28_distance, sym=False)
        # Native feature 29: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice 3', plane='XZ', offset=self.f29_offset) as s29:
            profile = s29.profile(start=(-1.075, -39.04875))
            profile.arc_through_to((-0.12374999999999993, -40.0), through=(-0.7963855337499999, -39.72138553375001))
            profile.line_to((0.12374999999999993, -40.0))
            profile.arc_through_to((1.075, -39.04875), through=(0.7963855337499999, -39.72138553375001))
            profile.line_to((1.075, 39.04875))
            profile.arc_through_to((0.12374999999999993, 40.0), through=(0.7963855337499999, 39.72138553375001))
            profile.line_to((-0.12374999999999993, 40.0))
            profile.arc_through_to((-1.075, 39.04875), through=(-0.7963855337499999, 39.72138553375001))
            profile.line_to((-1.075, -39.04875))
            profile.close()
        # Native feature 30: ExtrudeFeature
        body = body + s29.extrude(self.f30_distance, sym=False)
        # Native feature 31: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice 4', plane='XZ', offset=self.f31_offset) as s31:
            profile = s31.profile(start=(-1.0499999999999998, -39.065))
            profile.arc_through_to((-0.11499999999999994, -40.0), through=(-0.7761450449999998, -39.72614504500001))
            profile.line_to((0.11499999999999994, -40.0))
            profile.arc_through_to((1.0499999999999998, -39.065), through=(0.7761450449999998, -39.72614504500001))
            profile.line_to((1.0499999999999998, 39.065))
            profile.arc_through_to((0.11499999999999994, 40.0), through=(0.7761450449999998, 39.72614504500001))
            profile.line_to((-0.11499999999999994, 40.0))
            profile.arc_through_to((-1.0499999999999998, 39.065), through=(-0.7761450449999998, 39.72614504500001))
            profile.line_to((-1.0499999999999998, -39.065))
            profile.close()
        # Native feature 32: ExtrudeFeature
        body = body + s31.extrude(self.f32_distance, sym=False)
        # Native feature 33: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice 5', plane='XZ', offset=self.f33_offset) as s33:
            profile = s33.profile(start=(-1.025, -39.08125))
            profile.arc_through_to((-0.10624999999999994, -40.0), through=(-0.7559045562499999, -39.73090455625001))
            profile.line_to((0.10624999999999994, -40.0))
            profile.arc_through_to((1.025, -39.08125), through=(0.7559045562499999, -39.73090455625001))
            profile.line_to((1.025, 39.08125))
            profile.arc_through_to((0.10624999999999994, 40.0), through=(0.7559045562499999, 39.73090455625))
            profile.line_to((-0.10624999999999994, 40.0))
            profile.arc_through_to((-1.025, 39.08125), through=(-0.7559045562499999, 39.73090455625))
            profile.line_to((-1.025, -39.08125))
            profile.close()
        # Native feature 34: ExtrudeFeature
        body = body + s33.extrude(self.f34_distance, sym=False)
        # Native feature 35: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice 6', plane='XZ', offset=self.f35_offset) as s35:
            profile = s35.profile(start=(-0.9999999999999999, -39.0975))
            profile.arc_through_to((-0.09749999999999995, -40.0), through=(-0.7356640674999999, -39.73566406750001))
            profile.line_to((0.09749999999999995, -40.0))
            profile.arc_through_to((0.9999999999999999, -39.0975), through=(0.7356640674999999, -39.73566406750001))
            profile.line_to((0.9999999999999999, 39.0975))
            profile.arc_through_to((0.09749999999999995, 40.0), through=(0.7356640674999999, 39.735664067500004))
            profile.line_to((-0.09749999999999995, 40.0))
            profile.arc_through_to((-0.9999999999999999, 39.0975), through=(-0.7356640674999999, 39.735664067500004))
            profile.line_to((-0.9999999999999999, -39.0975))
            profile.close()
        # Native feature 36: ExtrudeFeature
        body = body + s35.extrude(self.f36_distance, sym=False)
        # Native feature 37: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice 7', plane='XZ', offset=self.f37_offset) as s37:
            profile = s37.profile(start=(-0.9749999999999999, -39.113749999999996))
            profile.arc_through_to((-0.08874999999999995, -40.0), through=(-0.7154235787499998, -39.74042357875001))
            profile.line_to((0.08874999999999995, -40.0))
            profile.arc_through_to((0.9749999999999999, -39.113749999999996), through=(0.7154235787499998, -39.74042357875001))
            profile.line_to((0.9749999999999999, 39.113749999999996))
            profile.arc_through_to((0.08874999999999995, 40.0), through=(0.7154235787499998, 39.740423578750004))
            profile.line_to((-0.08874999999999995, 40.0))
            profile.arc_through_to((-0.9749999999999999, 39.113749999999996), through=(-0.7154235787499998, 39.740423578750004))
            profile.line_to((-0.9749999999999999, -39.113749999999996))
            profile.close()
        # Native feature 38: ExtrudeFeature
        body = body + s37.extrude(self.f38_distance, sym=False)
        # Native feature 39: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice 8', plane='XZ', offset=self.f39_offset) as s39:
            profile = s39.profile(start=(-0.95, -39.129999999999995))
            profile.arc_through_to((-0.07999999999999996, -40.0), through=(-0.6951830899999999, -39.74518309000001))
            profile.line_to((0.07999999999999996, -40.0))
            profile.arc_through_to((0.95, -39.129999999999995), through=(0.6951830899999999, -39.74518309000001))
            profile.line_to((0.95, 39.129999999999995))
            profile.arc_through_to((0.07999999999999996, 40.0), through=(0.6951830899999999, 39.745183090000005))
            profile.line_to((-0.07999999999999996, 40.0))
            profile.arc_through_to((-0.95, 39.129999999999995), through=(-0.6951830899999999, 39.745183090000005))
            profile.line_to((-0.95, -39.129999999999995))
            profile.close()
        # Native feature 40: ExtrudeFeature
        body = body + s39.extrude(self.f40_distance, sym=False)
        # Native feature 41: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice 9', plane='XZ', offset=self.f41_offset) as s41:
            profile = s41.profile(start=(-0.9249999999999999, -39.146249999999995))
            profile.arc_through_to((-0.07124999999999997, -40.0), through=(-0.6749426012499999, -39.74994260125001))
            profile.line_to((0.07124999999999997, -40.0))
            profile.arc_through_to((0.9249999999999999, -39.146249999999995), through=(0.6749426012499999, -39.74994260125001))
            profile.line_to((0.9249999999999999, 39.146249999999995))
            profile.arc_through_to((0.07124999999999997, 40.0), through=(0.6749426012499999, 39.749942601250005))
            profile.line_to((-0.07124999999999997, 40.0))
            profile.arc_through_to((-0.9249999999999999, 39.146249999999995), through=(-0.6749426012499999, 39.749942601250005))
            profile.line_to((-0.9249999999999999, -39.146249999999995))
            profile.close()
        # Native feature 42: ExtrudeFeature
        body = body + s41.extrude(self.f42_distance, sym=False)
        # Native feature 43: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice 10', plane='XZ', offset=self.f43_offset) as s43:
            profile = s43.profile(start=(-0.8999999999999999, -39.162499999999994))
            profile.arc_through_to((-0.06249999999999997, -40.0), through=(-0.6547021124999999, -39.75470211250001))
            profile.line_to((0.06249999999999997, -40.0))
            profile.arc_through_to((0.8999999999999999, -39.162499999999994), through=(0.6547021124999999, -39.75470211250001))
            profile.line_to((0.8999999999999999, 39.162499999999994))
            profile.arc_through_to((0.06249999999999997, 40.0), through=(0.6547021124999999, 39.754702112500006))
            profile.line_to((-0.06249999999999997, 40.0))
            profile.arc_through_to((-0.8999999999999999, 39.162499999999994), through=(-0.6547021124999999, 39.754702112500006))
            profile.line_to((-0.8999999999999999, -39.162499999999994))
            profile.close()
        # Native feature 44: ExtrudeFeature
        body = body + s43.extrude(self.f44_distance, sym=False)
        # Native feature 45: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice 11', plane='XZ', offset=self.f45_offset) as s45:
            profile = s45.profile(start=(-0.8749999999999999, -39.178749999999994))
            profile.arc_through_to((-0.05374999999999998, -40.0), through=(-0.6344616237499999, -39.75946162375001))
            profile.line_to((0.05374999999999998, -40.0))
            profile.arc_through_to((0.8749999999999999, -39.178749999999994), through=(0.6344616237499999, -39.75946162375001))
            profile.line_to((0.8749999999999999, 39.178749999999994))
            profile.arc_through_to((0.05374999999999998, 40.0), through=(0.6344616237499999, 39.759461623750006))
            profile.line_to((-0.05374999999999998, 40.0))
            profile.arc_through_to((-0.8749999999999999, 39.178749999999994), through=(-0.6344616237499999, 39.759461623750006))
            profile.line_to((-0.8749999999999999, -39.178749999999994))
            profile.close()
        # Native feature 46: ExtrudeFeature
        body = body + s45.extrude(self.f46_distance, sym=False)
        # Native feature 47: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice 12', plane='XZ', offset=self.f47_offset) as s47:
            profile = s47.profile(start=(-0.8499999999999999, -39.19499999999999))
            profile.arc_through_to((-0.044999999999999984, -40.0), through=(-0.614221135, -39.764221135000014))
            profile.line_to((0.044999999999999984, -40.0))
            profile.arc_through_to((0.8499999999999999, -39.19499999999999), through=(0.614221135, -39.764221135000014))
            profile.line_to((0.8499999999999999, 39.19499999999999))
            profile.arc_through_to((0.044999999999999984, 40.0), through=(0.614221135, 39.764221135))
            profile.line_to((-0.044999999999999984, 40.0))
            profile.arc_through_to((-0.8499999999999999, 39.19499999999999), through=(-0.614221135, 39.764221135))
            profile.line_to((-0.8499999999999999, -39.19499999999999))
            profile.close()
        # Native feature 48: ExtrudeFeature
        body = body + s47.extrude(self.f48_distance, sym=False)
        # Native feature 49: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice 13', plane='XZ', offset=self.f49_offset) as s49:
            profile = s49.profile(start=(-0.825, -39.21124999999999))
            profile.arc_through_to((-0.03624999999999999, -40.0), through=(-0.5939806462499999, -39.768980646250014))
            profile.line_to((0.03624999999999999, -40.0))
            profile.arc_through_to((0.825, -39.21124999999999), through=(0.5939806462499999, -39.768980646250014))
            profile.line_to((0.825, 39.21124999999999))
            profile.arc_through_to((0.03624999999999999, 40.0), through=(0.5939806462499999, 39.76898064625))
            profile.line_to((-0.03624999999999999, 40.0))
            profile.arc_through_to((-0.825, 39.21124999999999), through=(-0.5939806462499999, 39.76898064625))
            profile.line_to((-0.825, -39.21124999999999))
            profile.close()
        # Native feature 50: ExtrudeFeature
        body = body + s49.extrude(self.f50_distance, sym=False)
        # Native feature 51: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice 14', plane='XZ', offset=self.f51_offset) as s51:
            profile = s51.profile(start=(-0.7999999999999998, -39.22749999999999))
            profile.arc_through_to((-0.027499999999999997, -40.0), through=(-0.5737401575, -39.773740157500015))
            profile.line_to((0.027499999999999997, -40.0))
            profile.arc_through_to((0.7999999999999998, -39.22749999999999), through=(0.5737401575, -39.773740157500015))
            profile.line_to((0.7999999999999998, 39.22749999999999))
            profile.arc_through_to((0.027499999999999997, 40.0), through=(0.5737401575, 39.7737401575))
            profile.line_to((-0.027499999999999997, 40.0))
            profile.arc_through_to((-0.7999999999999998, 39.22749999999999), through=(-0.5737401575, 39.7737401575))
            profile.line_to((-0.7999999999999998, -39.22749999999999))
            profile.close()
        # Native feature 52: ExtrudeFeature
        body = body + s51.extrude(self.f52_distance, sym=False)
        # Native feature 53: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice 15', plane='XZ', offset=self.f53_offset) as s53:
            profile = s53.profile(start=(-0.7749999999999999, -39.24374999999999))
            profile.arc_through_to((-0.01874999999999999, -40.0), through=(-0.55349966875, -39.778499668750015))
            profile.line_to((0.01874999999999999, -40.0))
            profile.arc_through_to((0.7749999999999999, -39.24374999999999), through=(0.55349966875, -39.778499668750015))
            profile.line_to((0.7749999999999999, 39.24374999999999))
            profile.arc_through_to((0.01874999999999999, 40.0), through=(0.55349966875, 39.77849966875))
            profile.line_to((-0.01874999999999999, 40.0))
            profile.arc_through_to((-0.7749999999999999, 39.24374999999999), through=(-0.55349966875, 39.77849966875))
            profile.line_to((-0.7749999999999999, -39.24374999999999))
            profile.close()
        # Native feature 54: ExtrudeFeature
        body = body + s53.extrude(self.f54_distance, sym=False)
        # Native feature 55: Sketch
        with Sketch(name='d1_Hub75FrameCouplerMiddle__middle seam guide slice 16', plane='XZ', offset=self.f55_offset) as s55:
            profile = s55.profile(start=(-0.7499999999999999, -39.25999999999999))
            profile.arc_through_to((-0.010000000000000009, -40.0), through=(-0.5332591799999999, -39.783259180000016))
            profile.line_to((0.010000000000000009, -40.0))
            profile.arc_through_to((0.7499999999999999, -39.25999999999999), through=(0.5332591799999999, -39.783259180000016))
            profile.line_to((0.7499999999999999, 39.25999999999999))
            profile.arc_through_to((0.010000000000000009, 40.0), through=(0.5332591799999999, 39.78325918))
            profile.line_to((-0.010000000000000009, 40.0))
            profile.arc_through_to((-0.7499999999999999, 39.25999999999999), through=(-0.5332591799999999, 39.78325918))
            profile.line_to((-0.7499999999999999, -39.25999999999999))
            profile.close()
        # Native feature 56: ExtrudeFeature
        body = body + s55.extrude(self.f56_distance, sym=False)
        return body

Reconstructed()
