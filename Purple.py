from manim import *


class kesh(Scene):
    def construct(self):
        t = Text("Throughout Heaven and Earth...", should_center=True,
                 fill_opacity=0.5, fill_color=PURE_YELLOW, stroke_color=[PURE_YELLOW]).shift(DOWN*2.4)
        ci = Circle(stroke_color=RED, fill_opacity=0.75,
                    fill_color=PURE_RED, radius=-1, sheen_factor=0.25).shift(LEFT*3.5)
        ci2 = Circle(stroke_color=BLUE, fill_opacity=0.75,
                     fill_color=PURE_BLUE, radius=1, sheen_factor=0.25).shift(RIGHT*3.5)
        pu = Circle(fill_color=PURPLE_C, radius=1.5,
                    stroke_color=PURPLE_D, fill_opacity=0.65, sheen_factor=0.25)
        bgr = Circle(stroke_color=WHITE, fill_opacity=0.1,
                     fill_color=WHITE, radius=20, sheen_factor=0.25)
        t2 = Text("I ALONE AM THE HONORED ONE.", should_center=True,
                  fill_opacity=0, fill_color=BLACK, stroke_color=[PURPLE])
        bgr2 = Circle(stroke_color=PURE_BLUE, fill_opacity=0.1,
                      fill_color=PURE_BLUE, radius=20, sheen_factor=0.25)
        bgr3 = Circle(stroke_color=PURE_RED, fill_opacity=0.1,
                      fill_color=PURE_RED, radius=20, sheen_factor=0.25)
        gr = VGroup(ci, ci2)
        gr2 = VGroup(bgr, pu)
        gr3 = VGroup(bgr2, bgr3)

        self.play(Write(t), Write(ci), Write(ci2), run_time=2),
        self.play(t.animate.shift(UP*5)),
        self.play(FadeOut(t))

        self.play(
            GrowFromEdge(bgr2, RIGHT, run_time=2.5),
            GrowFromEdge(bgr3, LEFT, run_time=2.5),
            Rotating(gr, about_point=(0, 0, 0), run_time=2)
        )

        self.play(ShrinkToCenter(gr3, run_time=2),
                  ci.animate.shift(RIGHT*6.5),
                  GrowFromCenter(gr2, run_time=3),
                  ci2.animate.shift(LEFT*6.5),
                  Write(t2, run_time=3),
                  ShrinkToCenter(gr, run_time=2)
                  )
        self.play(ShrinkToCenter(gr2), run_time=3)
        self.wait()
