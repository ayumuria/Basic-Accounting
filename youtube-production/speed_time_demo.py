from manim import *
import os

if os.environ.get("LESSON_VERTICAL") == "1":
    config.frame_width = config.frame_height * 9 / 16

class SpeedTimeDemo(Scene):
    """One learning objective: calculate distance from a speed-time graph."""

    def construct(self):
        self.camera.background_color = "#132233"
        title = Text("Speed–time graph", font_size=38, color=WHITE)
        axes = Axes(x_range=[0, 5, 1], y_range=[0, 4, 1],
                    x_length=5.4, y_length=3.0, tips=False,
                    axis_config={"color": WHITE, "include_numbers": False})
        origin = axes.c2p(0, 0)
        x_label = Text("Time (s)", font_size=22).next_to(axes.x_axis, DOWN, buff=0.27)
        y_label = Text("Speed (m/s)", font_size=22).next_to(axes.y_axis, UP, buff=0.13)
        tick0 = Text("0", font_size=20).next_to(origin, DOWN + LEFT, buff=0.07)
        tick4 = Text("4", font_size=20).next_to(axes.c2p(4, 0), DOWN, buff=0.08)
        tick3 = Text("3", font_size=20).next_to(axes.c2p(0, 3), LEFT, buff=0.08)
        area = Polygon(origin, axes.c2p(4, 0), axes.c2p(4, 3), axes.c2p(0, 3),
                       fill_color=TEAL_B, fill_opacity=0.30, stroke_width=0)
        top = Line(axes.c2p(0, 3), axes.c2p(4, 3), color=TEAL_A, stroke_width=6)
        edge = DashedLine(axes.c2p(4, 0), axes.c2p(4, 3), color=WHITE)
        question = Text("How far in 4 seconds?", font_size=28, color=WHITE)
        answer = Text("3 m/s × 4 s = 12 m", font_size=30, color=TEAL_A)
        graph = VGroup(axes, x_label, y_label, tick0, tick4, tick3, area, top, edge)
        whole = VGroup(title, graph, question).arrange(DOWN, buff=0.42)
        whole.scale_to_fit_width(min(config.frame_width - 0.65, whole.width))
        if whole.height > config.frame_height - 0.65:
            whole.scale_to_fit_height(config.frame_height - 0.65)
        answer.match_height(question).move_to(question)
        self.play(FadeIn(title), Create(axes), run_time=1)
        self.play(FadeIn(VGroup(x_label,y_label,tick0,tick4,tick3)), Create(top), run_time=1)
        self.play(FadeIn(question), run_time=0.5)
        self.wait(3)
        self.play(FadeIn(area), Create(edge), ReplacementTransform(question,answer), run_time=1)
        self.wait(1.5)
