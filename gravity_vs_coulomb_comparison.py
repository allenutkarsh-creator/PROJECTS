"""
Manim Animation: Universal Law of Gravitation vs Coulomb's Law Comparison

This script creates an educational animation comparing the Universal Law of Gravitation
to Coulomb's Law, highlighting their similarities in mathematical form.

Author: Utkarsh - Physics & Maths Educator
"""

from manim import *
import numpy as np


class GravityVsCoulombComparison(Scene):
    def construct(self):
        # Title
        title = Text("Universal Law of Gravitation vs Coulomb's Law", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(1)
        
        # Universal Law of Gravitation Section
        self.construct_gravity_section()
        self.wait(2)
        
        # Clear screen for Coulomb's Law
        self.clear()
        self.play(Write(title))
        
        # Coulomb's Law Section
        self.construct_coulomb_section()
        self.wait(2)
        
        # Final comparison
        self.construct_final_comparison()
        
    def construct_gravity_section(self):
        """Animate Universal Law of Gravitation"""
        
        # Section title
        gravity_title = Text("Universal Law of Gravitation", font_size=28, color=BLUE)
        gravity_title.move_to(UP * 2.5)
        self.play(Write(gravity_title))
        self.wait(1)
        
        # Step 1: Create two circles (masses) at distance d apart
        mass1 = Circle(radius=0.3, color=RED, fill_opacity=0.7)
        mass2 = Circle(radius=0.3, color=RED, fill_opacity=0.7)
        
        # Position circles
        mass1.move_to(LEFT * 2)
        mass2.move_to(RIGHT * 2)
        
        # Animate circle creation with surrounding animation
        self.play(
            DrawBorderThenFill(mass1),
            DrawBorderThenFill(mass2),
            run_time=2
        )
        
        # Add labels for masses
        m1_label = MathTex("m_1", font_size=24).next_to(mass1, DOWN)
        m2_label = MathTex("m_2", font_size=24).next_to(mass2, DOWN)
        
        self.play(Write(m1_label), Write(m2_label))
        self.wait(1)
        
        # Step 2: Animate distance between centers with horizontal line
        distance_line = Line(mass1.get_center(), mass2.get_center(), color=YELLOW)
        distance_label = MathTex("d", font_size=24, color=YELLOW)
        distance_label.next_to(distance_line, UP)
        
        # Highlight the distance
        self.play(
            Create(distance_line),
            Write(distance_label),
            run_time=2
        )
        
        # Flash the distance line to highlight it
        self.play(Flash(distance_line, flash_radius=0.5))
        self.wait(1)
        
        # Step 3: Animate proportionality relationships
        # F directly proportional to m1*m2
        prop1 = MathTex(r"F \propto m_1 \times m_2", font_size=32)
        prop1.move_to(DOWN * 1)
        
        self.play(Write(prop1))
        self.wait(1)
        
        # F inversely proportional to d^2 (below the first)
        prop2 = MathTex(r"F \propto \frac{1}{d^2}", font_size=32)
        prop2.move_to(DOWN * 1.8)
        
        self.play(Write(prop2))
        self.wait(1)
        
        # Step 4: Morph proportionalities into one equation
        combined_prop = MathTex(r"F \propto \frac{m_1 \times m_2}{d^2}", font_size=32)
        combined_prop.move_to(DOWN * 2.5)
        
        self.play(
            Transform(VGroup(prop1, prop2), combined_prop),
            run_time=2
        )
        self.wait(1)
        
        # Remove proportionality by introducing constant G
        final_equation = MathTex(r"F = G \frac{m_1 \times m_2}{d^2}", font_size=32)
        final_equation.move_to(DOWN * 3.2)
        
        self.play(Write(final_equation))
        self.wait(1)
        
        # Step 5: Introduce G as Gravitational Constant
        g_constant = MathTex(r"G = 6.73 \times 10^{-23} \, \text{Nm}^2/\text{kg}^2", font_size=24)
        g_constant.move_to(DOWN * 4)
        g_constant_label = Text("Gravitational Constant", font_size=20, color=GREEN)
        g_constant_label.next_to(g_constant, DOWN)
        
        self.play(Write(g_constant))
        self.play(Write(g_constant_label))
        self.wait(2)
        
    def construct_coulomb_section(self):
        """Animate Coulomb's Law"""
        
        # Section title
        coulomb_title = Text("Coulomb's Law", font_size=28, color=PURPLE)
        coulomb_title.move_to(UP * 2.5)
        self.play(Write(coulomb_title))
        self.wait(1)
        
        # Step 1: Create two circles (charges) at distance r apart
        charge1 = Circle(radius=0.3, color=BLUE, fill_opacity=0.7)
        charge2 = Circle(radius=0.3, color=BLUE, fill_opacity=0.7)
        
        # Position circles
        charge1.move_to(LEFT * 2)
        charge2.move_to(RIGHT * 2)
        
        # Animate circle creation with surrounding animation
        self.play(
            DrawBorderThenFill(charge1),
            DrawBorderThenFill(charge2),
            run_time=2
        )
        
        # Add labels for charges
        q1_label = MathTex("q_1", font_size=24).next_to(charge1, DOWN)
        q2_label = MathTex("q_2", font_size=24).next_to(charge2, DOWN)
        
        self.play(Write(q1_label), Write(q2_label))
        self.wait(1)
        
        # Step 2: Animate distance between centers with horizontal line
        distance_line = Line(charge1.get_center(), charge2.get_center(), color=ORANGE)
        distance_label = MathTex("r", font_size=24, color=ORANGE)
        distance_label.next_to(distance_line, UP)
        
        # Highlight the distance
        self.play(
            Create(distance_line),
            Write(distance_label),
            run_time=2
        )
        
        # Flash the distance line to highlight it
        self.play(Flash(distance_line, flash_radius=0.5))
        self.wait(1)
        
        # Step 3: Animate proportionality relationships
        # F directly proportional to q1*q2
        prop1 = MathTex(r"F \propto q_1 \times q_2", font_size=32)
        prop1.move_to(DOWN * 1)
        
        self.play(Write(prop1))
        self.wait(1)
        
        # F inversely proportional to r^2 (below the first)
        prop2 = MathTex(r"F \propto \frac{1}{r^2}", font_size=32)
        prop2.move_to(DOWN * 1.8)
        
        self.play(Write(prop2))
        self.wait(1)
        
        # Step 4: Morph proportionalities into one equation
        combined_prop = MathTex(r"F \propto \frac{q_1 \times q_2}{r^2}", font_size=32)
        combined_prop.move_to(DOWN * 2.5)
        
        self.play(
            Transform(VGroup(prop1, prop2), combined_prop),
            run_time=2
        )
        self.wait(1)
        
        # Remove proportionality by introducing constant K
        final_equation = MathTex(r"F = K \frac{q_1 \times q_2}{r^2}", font_size=32)
        final_equation.move_to(DOWN * 3.2)
        
        self.play(Write(final_equation))
        self.wait(1)
        
        # Step 5: Introduce K as Coulomb's Constant
        k_constant = MathTex(r"K = 9 \times 10^{9} \, \text{Nm}^2/\text{C}^2", font_size=24)
        k_constant.move_to(DOWN * 4)
        k_constant_label = Text("Coulomb's Constant", font_size=20, color=GREEN)
        k_constant_label.next_to(k_constant, DOWN)
        
        self.play(Write(k_constant))
        self.play(Write(k_constant_label))
        self.wait(2)
        
    def construct_final_comparison(self):
        """Create final side-by-side comparison"""
        
        # Clear screen
        self.clear()
        
        # Final comparison title
        comparison_title = Text("Comparison: Striking Similarities!", font_size=32, color=GOLD)
        comparison_title.to_edge(UP)
        self.play(Write(comparison_title))
        self.wait(1)
        
        # Side-by-side comparison
        gravity_eq = MathTex(r"F_g = G \frac{m_1 m_2}{d^2}", font_size=28, color=RED)
        gravity_eq.move_to(LEFT * 3)
        gravity_label = Text("Universal Gravitation", font_size=20, color=RED)
        gravity_label.next_to(gravity_eq, DOWN)
        
        coulomb_eq = MathTex(r"F_e = K \frac{q_1 q_2}{r^2}", font_size=28, color=BLUE)
        coulomb_eq.move_to(RIGHT * 3)
        coulomb_label = Text("Coulomb's Law", font_size=20, color=BLUE)
        coulomb_label.next_to(coulomb_eq, DOWN)
        
        # Animate both equations appearing
        self.play(
            Write(gravity_eq),
            Write(gravity_label),
            Write(coulomb_eq),
            Write(coulomb_label),
            run_time=2
        )
        self.wait(1)
        
        # Highlight similarities
        similarities = VGroup(
            Text("Both follow inverse square law:", font_size=24),
            MathTex(r"F \propto \frac{1}{\text{distance}^2}", font_size=24),
            Text("Both depend on product of properties:", font_size=24),
            MathTex(r"F \propto \text{property}_1 \times \text{property}_2", font_size=24),
            Text("Both use fundamental constants", font_size=24)
        )
        similarities.arrange(DOWN, buff=0.3)
        similarities.move_to(DOWN * 1.5)
        
        # Animate similarities one by one
        for similarity in similarities:
            self.play(Write(similarity))
            self.wait(0.8)
        
        # Final highlight
        self.play(
            Flash(gravity_eq, flash_radius=1),
            Flash(coulomb_eq, flash_radius=1),
            run_time=2
        )
        
        self.wait(3)


# Alternative simplified version for testing without full manim installation
class SimpleGravityVsCoulomb(Scene):
    """Simplified version focusing on key equations"""
    
    def construct(self):
        # Title
        title = Text("Physics Laws Comparison", font_size=36)
        self.play(Write(title))
        self.wait(1)
        
        # Gravity equation
        gravity = MathTex(r"F_g = G \frac{m_1 m_2}{d^2}")
        gravity.move_to(UP)
        
        # Coulomb equation
        coulomb = MathTex(r"F_e = K \frac{q_1 q_2}{r^2}")
        coulomb.move_to(DOWN)
        
        # Show equations
        self.play(Write(gravity))
        self.play(Write(coulomb))
        
        self.wait(2)


if __name__ == "__main__":
    # Instructions for running the animation
    print("To run this animation, use:")
    print("manim gravity_vs_coulomb_comparison.py GravityVsCoulombComparison")
    print("")
    print("For high quality:")
    print("manim -qh gravity_vs_coulomb_comparison.py GravityVsCoulombComparison")
    print("")
    print("For simplified version:")
    print("manim gravity_vs_coulomb_comparison.py SimpleGravityVsCoulomb")