# 🌊 Marine Predators Algorithm Visualizer 🦈

An interactive **Streamlit** web application that visualizes the **Marine Predators Algorithm (MPA)** — a nature-inspired metaheuristic optimization algorithm based on the foraging behavior of ocean predators.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

---

## ✨ Features

### 🐟 Ocean-Themed Visualization
- **Fish emojis (🐟)** represent prey particles (population)
- **Shark emoji (🦈)** represents the top predator (best solution)
- Light blue ocean background with smooth animations

### 📊 Dynamic Phase Tracking
Real-time phase indicator showing the algorithm's current state:

| Phase | Condition | Strategy | Color |
|-------|-----------|----------|-------|
| 🌊 Phase 1 | Iteration < 1/3 | Exploration (Brownian Motion) | Blue |
| ⚠️ Phase 2 | 1/3 ≤ Iteration < 2/3 | Transition (Mixed) | Orange |
| 🎯 Phase 3 | Iteration ≥ 2/3 | Exploitation (Lévy Flight) | Red |

### 📐 Custom Fitness Functions
Enter any mathematical formula using `x` and `y` variables:
```python
x**2 + y**2                    # Sphere function
np.sin(x) * np.cos(y)          # Trigonometric
(x-1)**2 + (y+2)**2            # Shifted minimum
x**2 + y**2 + 10*np.sin(x*y)   # Complex landscape
```

### 🎛️ Interactive Controls
- **Population Size**: 10-100 prey particles
- **Max Iterations**: 50-500 optimization steps
- **Animation Speed**: 50-500ms delay between frames
- **Search Space Bounds**: Customizable X/Y ranges
- **FADs Probability**: Fish Aggregating Devices effect

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+

### Installation

```bash
# Clone or navigate to the project
cd mpa_visualizer

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

### Access
Open your browser at **http://localhost:8501**

---

## 🧬 Algorithm Overview

The **Marine Predators Algorithm** simulates the relationship between predator and prey in ocean ecosystems:

1. **Phase 1 (Exploration)**: Prey moves faster than predator → Wide area search using Brownian motion
2. **Phase 2 (Transition)**: Equal velocities → Mixed Lévy and Brownian strategies  
3. **Phase 3 (Exploitation)**: Predator moves faster → Intensive local search using Lévy flight
4. **FADs Effect**: Random perturbations to escape local optima

---

## 📁 Project Structure

```
mpa_visualizer/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

---

## 📦 Dependencies

| Package | Purpose |
|---------|---------|
| `streamlit` | Web application framework |
| `numpy` | Numerical computations |
| `plotly` | Interactive visualizations |

---

## 📜 License

MIT License - Feel free to use and modify!

---

## 🙏 Acknowledgments

Based on the Marine Predators Algorithm by Faramarzi et al. (2020):
> *"Marine Predators Algorithm: A nature-inspired metaheuristic"*

---

<p align="center">
  Made with 🌊 by the ocean 🦈
</p>
