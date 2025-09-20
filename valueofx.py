from manim import *

# Set the scene to 1080p vertical (9:16 aspect ratio)
config.pixel_width = 1080
config.pixel_height = 1920

class SolveEquation(Scene):
    def construct(self):
        # Background
        self.camera.background_color = "#0d0d0d"
        
        # Create and add the watermark
        watermark = Text("@usacademyedu", font_size=30)
        watermark.set_color_by_gradient(PURPLE, PINK)
        watermark.set_opacity(0.99)
        watermark.to_edge(DOWN).shift(DOWN * 0.5)
        self.add(watermark)

        # Step 1: Title with flashy animation and positioned at the top
        title = Text("Let's Find x", font_size=72)
        title.set_color_by_gradient(RED, ORANGE, YELLOW)
        self.play(
            Write(title, run_time=2),
            watermark.animate.set_color_by_gradient(RED, ORANGE).set_opacity(0.6)
        )
        self.play(
            title.animate.scale(1.1).set_color_by_gradient(BLUE, TEAL, GREEN),
            watermark.animate.set_color_by_gradient(ORANGE, YELLOW).set_opacity(0.8)
        )
        self.play(
            title.animate.scale(1).set_color_by_gradient(RED, ORANGE, YELLOW),
            watermark.animate.set_color_by_gradient(TEAL, GREEN).set_opacity(0.6)
        )
        self.play(title.animate.to_edge(UP))
        self.wait(1)

        # Step 2: Original equation
        eq = MathTex(r"x^{\tfrac{2}{3}} - 5x^{\tfrac{1}{3}} + 6 = 0").scale(1.8)
        eq.set_color_by_gradient(PURPLE, PINK)
        self.play(
            Write(eq),
            watermark.animate.set_color_by_gradient(PURPLE, PINK).set_opacity(0.99)
        )
        self.wait(2)
        self.play(eq.animate.move_to(ORIGIN))

        # Step 3: Substitution
        sub = MathTex(r"u = x^{\tfrac{1}{3}}").scale(1.8)
        sub.set_color_by_gradient(TEAL, BLUE_C)
        sq = MathTex(r"u^2 = x^{\tfrac{2}{3}}").scale(1.8)
        sq.set_color_by_gradient(ORANGE, YELLOW)
        sub_group = VGroup(sub, sq).arrange(RIGHT, buff=2.5)
        
        self.play(
            FadeOut(eq),
            watermark.animate.set_color_by_gradient(BLUE_C, TEAL)
        )
        self.play(Write(sub_group))
        self.wait(2)

        # Step 4: Quadratic equation
        quad = MathTex(r"u^2 - 5u + 6 = 0").scale(1.8)
        quad.set_color_by_gradient(GREEN, TEAL)
        self.play(
            FadeOut(sub_group),
            watermark.animate.set_color_by_gradient(GREEN, TEAL)
        )
        self.play(Write(quad))
        self.wait(2)

        # Step 5: Factoring
        factored = MathTex(r"(u - 2)(u - 3) = 0").scale(1.8)
        factored.set_color_by_gradient(BLUE_C, TEAL_A)
        self.play(
            FadeOut(quad),
            watermark.animate.set_color_by_gradient(BLUE_C, TEAL_A)
        )
        self.wait(0.5)
        self.play(Write(factored))
        self.wait(2)

        # Step 6: Solve for u
        u1 = MathTex(r"u = 2").scale(1.8)
        u1.set_color_by_gradient(PINK, RED)
        u2 = MathTex(r"u = 3").scale(1.8)
        u2.set_color_by_gradient(ORANGE, GOLD)
        u_group = VGroup(u1, u2).arrange(RIGHT, buff=2.5)
        
        self.play(
            FadeOut(factored),
            watermark.animate.set_color_by_gradient(PINK, RED)
        )
        self.play(Write(u_group))
        self.wait(2)

        # Step 7: Solve for x (from u1)
        self.play(
            FadeOut(u2),
            watermark.animate.set_color_by_gradient(ORANGE, GOLD)
        )
        back1 = MathTex(r"x^{\tfrac{1}{3}} = 2").scale(1.8)
        back1.set_color_by_gradient(PINK, LIGHT_PINK)
        sol1 = MathTex(r"x = 8").scale(2)
        sol1.set_color_by_gradient(GREEN, TEAL)
        
        solution1_group = VGroup(back1, sol1).arrange(DOWN, buff=1.5)
        self.play(
            Transform(u1, back1),
            watermark.animate.set_color_by_gradient(GREEN, TEAL)
        )
        self.play(Write(sol1))
        self.wait(2)
        self.play(solution1_group.animate.move_to(ORIGIN))

        # Step 8: Solve for x (from u2)
        self.play(FadeOut(solution1_group, u1))
        
        back2 = MathTex(r"x^{\tfrac{1}{3}} = 3").scale(1.8)
        back2.set_color_by_gradient(ORANGE, GOLD)
        sol2 = MathTex(r"x = 27").scale(2)
        sol2.set_color_by_gradient(BLUE, PURPLE)
        
        solution2_group = VGroup(back2, sol2).arrange(DOWN, buff=1.5)
        self.play(
            Write(solution2_group),
            watermark.animate.set_color_by_gradient(BLUE, PURPLE)
        )
        self.wait(2)
        self.play(solution2_group.animate.move_to(ORIGIN))
        
        # End the video with a blank frame and social handle
        self.play(FadeOut(solution2_group))
        self.play(FadeOut(title, watermark))
        final_text = Text("Follow: @usacademyedu", font_size=72)
        final_text.set_color_by_gradient(RED, ORANGE, YELLOW)
        self.play(Write(final_text))
        self.play(final_text.animate.scale(1.1), run_time=1)
        self.play(final_text.animate.scale(1/1.1), run_time=1)
        self.wait(2)
