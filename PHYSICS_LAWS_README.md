# Physics Laws Comparison: Universal Gravitation vs Coulomb's Law

This project creates educational animations comparing the Universal Law of Gravitation to Coulomb's Law, highlighting their mathematical similarities and physical significance.

## 📚 Overview

This educational tool demonstrates the striking similarities between two fundamental physics laws:
- **Universal Law of Gravitation**: Describes gravitational attraction between masses
- **Coulomb's Law**: Describes electrostatic force between charges

Both laws follow the same mathematical pattern: an inverse square law with force proportional to the product of properties.

## 🎯 Features

### Manim Animation (`gravity_vs_coulomb_comparison.py`)
- Complete step-by-step animated demonstration
- Visual representation of masses/charges and distances
- Animated transitions between proportionality relationships
- Morphing animations showing equation development
- Side-by-side comparison highlighting similarities

### Simple Text Demo (`simple_physics_demo.py`)
- Interactive terminal-based demonstration
- Works without any graphics dependencies
- Step-by-step walkthrough of both laws
- Visual ASCII representations
- Educational comparison table

## 🚀 Quick Start

### Option 1: Full Manim Animation (Recommended)

1. **Install Dependencies**:
   ```bash
   # Install system dependencies (Ubuntu/Debian)
   sudo apt update
   sudo apt install libpango1.0-dev libcairo2-dev pkg-config
   
   # Install Python dependencies
   pip install -r requirements.txt
   ```

2. **Run the Animation**:
   ```bash
   # High quality animation
   manim -qh gravity_vs_coulomb_comparison.py GravityVsCoulombComparison
   
   # Medium quality (faster)
   manim -qm gravity_vs_coulomb_comparison.py GravityVsCoulombComparison
   
   # Preview mode (fastest)
   manim -p gravity_vs_coulomb_comparison.py GravityVsCoulombComparison
   ```

3. **For Simplified Version**:
   ```bash
   manim gravity_vs_coulomb_comparison.py SimpleGravityVsCoulomb
   ```

### Option 2: Simple Text Demonstration

No dependencies required! Just run:
```bash
python3 simple_physics_demo.py
```

## 📖 Educational Content

### Universal Law of Gravitation
1. **Setup**: Two masses (m₁, m₂) separated by distance d
2. **Force Relationships**:
   - F ∝ m₁ × m₂ (directly proportional to mass product)
   - F ∝ 1/d² (inversely proportional to distance squared)
3. **Final Equation**: F = G(m₁m₂)/d²
4. **Constant**: G = 6.73 × 10⁻²³ Nm²/kg² (Gravitational constant)

### Coulomb's Law
1. **Setup**: Two charges (q₁, q₂) separated by distance r
2. **Force Relationships**:
   - F ∝ q₁ × q₂ (directly proportional to charge product)
   - F ∝ 1/r² (inversely proportional to distance squared)
3. **Final Equation**: F = K(q₁q₂)/r²
4. **Constant**: K = 9 × 10⁹ Nm²/C² (Coulomb's constant)

### Key Similarities
- **Inverse Square Law**: Both forces decrease with the square of distance
- **Product Dependence**: Force depends on the product of the interacting properties
- **Fundamental Constants**: Both use universal constants of nature
- **Mathematical Structure**: F = constant × (property₁ × property₂)/distance²

## 🎨 Animation Details

The manim animation follows these specific steps as requested:

### For Universal Gravitation:
1. Creates two red circles representing masses with labels m₁ and m₂
2. Animates distance line with highlighting and labels it as 'd'
3. Shows F ∝ m₁×m₂, then F ∝ 1/d² below it
4. Morphs both proportionalities into combined form
5. Introduces gravitational constant G with its value

### For Coulomb's Law:
1. Creates two blue circles representing charges with labels q₁ and q₂
2. Animates distance line with highlighting and labels it as 'r'
3. Shows F ∝ q₁×q₂, then F ∝ 1/r² below it
4. Morphs both proportionalities into combined form
5. Introduces Coulomb's constant K with its value

## 🔧 Technical Requirements

### For Manim Animation:
- Python 3.8+
- Manim Community Edition
- System dependencies (Pango, Cairo)
- NumPy, Matplotlib

### For Simple Demo:
- Python 3.6+ (no additional dependencies)

## 📝 Usage Examples

### Running Specific Scenes:
```bash
# Full comparison with both laws
manim gravity_vs_coulomb_comparison.py GravityVsCoulombComparison

# Simplified version
manim gravity_vs_coulomb_comparison.py SimpleGravityVsCoulomb
```

### Output Options:
- Video files generated in `media/videos/`
- Multiple quality options available
- Can generate GIF animations with `-g` flag

## 🎓 Educational Applications

This tool is perfect for:
- Physics classrooms and lectures
- Online education content
- Student self-study
- Demonstrating mathematical patterns in physics
- Introducing fundamental forces

## 🤝 Contributing

Feel free to contribute by:
- Adding more physics laws comparisons
- Improving animations
- Creating additional educational content
- Fixing bugs or improving documentation

## 📄 License

This educational content is created to promote physics learning and understanding.

---

**Created by Utkarsh - Physics & Maths Educator**  
*"Empowering minds to question, explore, and create."*