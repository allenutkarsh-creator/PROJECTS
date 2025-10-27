#!/usr/bin/env python3
"""
Simple Text-Based Demonstration: Universal Law of Gravitation vs Coulomb's Law
This script provides a step-by-step text demonstration when manim is not available.

Author: Utkarsh - Physics & Maths Educator
"""

import time
import os


def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_step(step_text, delay=2):
    """Print a step with a delay for animation effect"""
    print(step_text)
    time.sleep(delay)


def print_centered(text):
    """Print text centered in terminal"""
    terminal_width = 80
    print(text.center(terminal_width))


def demonstrate_gravity():
    """Demonstrate Universal Law of Gravitation step by step"""
    clear_screen()
    print_centered("=" * 60)
    print_centered("UNIVERSAL LAW OF GRAVITATION")
    print_centered("=" * 60)
    print()
    
    # Step 1: Create visual representation of masses
    print_step("Step 1: Two masses at distance d apart")
    print()
    print("    [m₁]  ←―――――――― d ――――――――→  [m₂]")
    print("     ●                                ●")
    print("   mass 1                        mass 2")
    print()
    
    # Step 2: Show distance
    print_step("Step 2: Distance between centers highlighted")
    print()
    print("    [m₁]  ←════════ d ════════→  [m₂]")
    print("     ●     (highlighted line)      ●")
    print()
    
    # Step 3: Show proportionalities
    print_step("Step 3: Force relationships")
    print()
    print("    F ∝ m₁ × m₂    (Force directly proportional to product of masses)")
    print()
    print_step("", 1)
    print("    F ∝ 1/d²       (Force inversely proportional to square of distance)")
    print()
    
    # Step 4: Combine proportionalities
    print_step("Step 4: Combining proportionalities")
    print()
    print("    F ∝ (m₁ × m₂)/d²")
    print()
    
    # Step 5: Introduce constant
    print_step("Step 5: Removing proportionality with gravitational constant")
    print()
    print("    F = G × (m₁ × m₂)/d²")
    print()
    print("    Where G = 6.73 × 10⁻²³ Nm²/kg²")
    print("    (Gravitational Constant)")
    print()
    
    print_step("Universal Law of Gravitation Complete!", 3)


def demonstrate_coulomb():
    """Demonstrate Coulomb's Law step by step"""
    clear_screen()
    print_centered("=" * 60)
    print_centered("COULOMB'S LAW")
    print_centered("=" * 60)
    print()
    
    # Step 1: Create visual representation of charges
    print_step("Step 1: Two charges at distance r apart")
    print()
    print("    [q₁]  ←―――――――― r ――――――――→  [q₂]")
    print("     ⊕                                ⊕")
    print("  charge 1                       charge 2")
    print()
    
    # Step 2: Show distance
    print_step("Step 2: Distance between centers highlighted")
    print()
    print("    [q₁]  ←════════ r ════════→  [q₂]")
    print("     ⊕     (highlighted line)      ⊕")
    print()
    
    # Step 3: Show proportionalities
    print_step("Step 3: Force relationships")
    print()
    print("    F ∝ q₁ × q₂    (Force directly proportional to product of charges)")
    print()
    print_step("", 1)
    print("    F ∝ 1/r²       (Force inversely proportional to square of distance)")
    print()
    
    # Step 4: Combine proportionalities
    print_step("Step 4: Combining proportionalities")
    print()
    print("    F ∝ (q₁ × q₂)/r²")
    print()
    
    # Step 5: Introduce constant
    print_step("Step 5: Removing proportionality with Coulomb's constant")
    print()
    print("    F = K × (q₁ × q₂)/r²")
    print()
    print("    Where K = 9 × 10⁹ Nm²/C²")
    print("    (Coulomb's Constant)")
    print()
    
    print_step("Coulomb's Law Complete!", 3)


def show_comparison():
    """Show final comparison between both laws"""
    clear_screen()
    print_centered("=" * 70)
    print_centered("COMPARISON: STRIKING SIMILARITIES!")
    print_centered("=" * 70)
    print()
    
    print_step("Side by Side Comparison:")
    print()
    
    print("┌─────────────────────────────────┬─────────────────────────────────┐")
    print("│        UNIVERSAL GRAVITATION    │          COULOMB'S LAW          │")
    print("├─────────────────────────────────┼─────────────────────────────────┤")
    print("│                                 │                                 │")
    print("│    F = G × (m₁ × m₂)/d²        │    F = K × (q₁ × q₂)/r²        │")
    print("│                                 │                                 │")
    print("│  G = 6.73 × 10⁻²³ Nm²/kg²     │  K = 9 × 10⁹ Nm²/C²           │")
    print("│                                 │                                 │")
    print("└─────────────────────────────────┴─────────────────────────────────┘")
    print()
    
    print_step("Key Similarities:")
    print()
    print("✓ Both follow inverse square law: F ∝ 1/distance²")
    print_step("", 1)
    print("✓ Both depend on product of properties: F ∝ property₁ × property₂")
    print_step("", 1)
    print("✓ Both use fundamental constants of nature")
    print_step("", 1)
    print("✓ Both describe fundamental forces in physics")
    print()
    
    print_step("Mathematical Form:")
    print()
    print("    Both laws have the same mathematical structure:")
    print("    F = constant × (property₁ × property₂)/distance²")
    print()
    
    print_centered("*** PHYSICS REVEALS UNIVERSAL PATTERNS! ***")


def main():
    """Main demonstration function"""
    try:
        print_centered("PHYSICS LAWS COMPARISON")
        print_centered("Preparing demonstration...")
        time.sleep(2)
        
        # Run demonstrations
        demonstrate_gravity()
        
        input("\nPress Enter to continue to Coulomb's Law...")
        
        demonstrate_coulomb()
        
        input("\nPress Enter to see the comparison...")
        
        show_comparison()
        
        input("\nPress Enter to exit...")
        
    except KeyboardInterrupt:
        print("\n\nDemonstration interrupted by user.")
    except Exception as e:
        print(f"\nError occurred: {e}")
    finally:
        print("\nThank you for exploring physics with us!")


if __name__ == "__main__":
    main()