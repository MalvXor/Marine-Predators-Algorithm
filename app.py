"""
Marine Predators Algorithm (MPA) Visualization
A Streamlit application with ocean-themed graphics, phase tracking, and custom function input.
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
import time
import math

# Page configuration
st.set_page_config(
    page_title="🌊 Marine Predators Algorithm Visualizer",
    page_icon="🦈",
    layout="wide"
)

# Custom CSS for ocean theme
st.markdown("""
<style>
    .main {
        background: linear-gradient(180deg, #e0f7fa 0%, #b2ebf2 100%);
    }
    .stApp {
        background: linear-gradient(180deg, #e0f7fa 0%, #b2ebf2 100%);
    }
    .phase-box {
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        font-size: 1.5em;
        font-weight: bold;
        margin-bottom: 20px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    .phase-1 {
        background: linear-gradient(135deg, #0077be 0%, #00a8cc 100%);
        color: white;
    }
    .phase-2 {
        background: linear-gradient(135deg, #ff8c00 0%, #ffa500 100%);
        color: white;
    }
    .phase-3 {
        background: linear-gradient(135deg, #dc143c 0%, #ff4444 100%);
        color: white;
    }
    .stats-box {
        background: rgba(255,255,255,0.85);
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown("# 🌊 Marine Predators Algorithm Visualizer 🦈")
st.markdown("*Watch the ocean ecosystem optimize in real-time!*")

# Sidebar controls
st.sidebar.header("🎛️ Algorithm Parameters")

population_size = st.sidebar.slider(
    "🐟 Population Size (Prey)", 
    min_value=10, max_value=100, value=30, step=5
)

max_iterations = st.sidebar.slider(
    "🔄 Max Iterations", 
    min_value=50, max_value=500, value=100, step=10
)

animation_speed = st.sidebar.slider(
    "⚡ Animation Speed (ms)", 
    min_value=50, max_value=500, value=150, step=50
)

st.sidebar.markdown("---")
st.sidebar.header("📐 Custom Fitness Function")
st.sidebar.markdown("Use `x` and `y` as variables. NumPy is available as `np`.")

default_function = "x**2 + y**2"
custom_function = st.sidebar.text_input(
    "Enter your formula:",
    value=default_function,
    help="Examples: x**2 + y**2, np.sin(x)*np.cos(y), (x-1)**2 + (y-2)**2"
)

st.sidebar.markdown("---")
st.sidebar.header("🌍 Search Space")
x_min = st.sidebar.number_input("X Min", value=-10.0)
x_max = st.sidebar.number_input("X Max", value=10.0)
y_min = st.sidebar.number_input("Y Min", value=-10.0)
y_max = st.sidebar.number_input("Y Max", value=10.0)

st.sidebar.markdown("---")
st.sidebar.header("🎚️ MPA Parameters")
fads_prob = st.sidebar.slider("FADs Probability", 0.0, 1.0, 0.2, 0.05)


def fitness_function(x, y):
    """Evaluate the custom fitness function."""
    try:
        result = eval(custom_function)
        return result
    except Exception as e:
        st.error(f"Error in fitness function: {e}")
        return x**2 + y**2


def levy_flight(n, beta=1.5):
    """Generate Lévy flight step sizes."""
    sigma_u = (math.gamma(1 + beta) * np.sin(np.pi * beta / 2) / 
               (math.gamma((1 + beta) / 2) * beta * 2**((beta - 1) / 2)))**(1 / beta)
    u = np.random.randn(n) * sigma_u
    v = np.random.randn(n)
    step = u / (np.abs(v)**(1 / beta))
    return step


def brownian_motion(n):
    """Generate Brownian motion step sizes."""
    return np.random.randn(n)


def initialize_population(pop_size, bounds):
    """Initialize the prey population randomly."""
    x = np.random.uniform(bounds[0], bounds[1], pop_size)
    y = np.random.uniform(bounds[2], bounds[3], pop_size)
    return np.column_stack((x, y))


def get_phase_info(iteration, max_iter):
    """Get the current phase information based on iteration progress."""
    ratio = iteration / max_iter
    
    if ratio < 1/3:
        phase = 1
        title = "🌊 PHASE 1: High Velocity Ratio (Exploration/Scouting)"
        color = "phase-1"
        description = "Prey moves faster than predator - Wide area exploration using Brownian motion"
    elif ratio < 2/3:
        phase = 2
        title = "⚠️ PHASE 2: Unit Velocity Ratio (Transition)"
        color = "phase-2"
        description = "Equal velocities - Mixed Lévy and Brownian motion strategies"
    else:
        phase = 3
        title = "🎯 PHASE 3: Low Velocity Ratio (Exploitation/Hunting)"
        color = "phase-3"
        description = "Predator moves faster - Intensive local search using Lévy flight"
    
    return phase, title, color, description


def create_ocean_plot(prey_positions, best_position, best_fitness, iteration, max_iter, bounds):
    """Create the ocean-themed Plotly visualization."""
    
    fig = go.Figure()
    
    # Add prey (fish) as text markers with fish emoji
    fig.add_trace(go.Scatter(
        x=prey_positions[:, 0],
        y=prey_positions[:, 1],
        mode='text',
        text=['🐟'] * len(prey_positions),
        textfont=dict(size=20),
        name='Prey (Fish)',
        hovertemplate='Fish<br>X: %{x:.3f}<br>Y: %{y:.3f}<extra></extra>'
    ))
    
    # Add predator (shark) as larger text marker
    fig.add_trace(go.Scatter(
        x=[best_position[0]],
        y=[best_position[1]],
        mode='text',
        text=['🦈'],
        textfont=dict(size=40),
        name='Top Predator (Shark)',
        hovertemplate='Shark (Best)<br>X: %{x:.3f}<br>Y: %{y:.3f}<br>Fitness: ' + f'{best_fitness:.6f}<extra></extra>'
    ))
    
    # Update layout with ocean theme
    fig.update_layout(
        title=dict(
            text=f"🌊 Ocean Ecosystem - Iteration {iteration}/{max_iter}",
            font=dict(size=24, color='#0077be')
        ),
        xaxis=dict(
            title="X Position",
            range=[bounds[0] - 1, bounds[1] + 1],
            gridcolor='rgba(0,119,190,0.2)',
            zerolinecolor='rgba(0,119,190,0.3)'
        ),
        yaxis=dict(
            title="Y Position",
            range=[bounds[2] - 1, bounds[3] + 1],
            gridcolor='rgba(0,119,190,0.2)',
            zerolinecolor='rgba(0,119,190,0.3)'
        ),
        plot_bgcolor='rgba(173,216,230,0.6)',
        paper_bgcolor='rgba(224,247,250,0.8)',
        showlegend=True,
        legend=dict(
            x=0.02,
            y=0.98,
            bgcolor='rgba(255,255,255,0.8)',
            bordercolor='rgba(0,119,190,0.5)',
            borderwidth=1
        ),
        height=600
    )
    
    return fig


def run_mpa():
    """Run the Marine Predators Algorithm with visualization."""
    
    bounds = [x_min, x_max, y_min, y_max]
    
    # Initialize population
    prey = initialize_population(population_size, bounds)
    
    # Evaluate initial fitness
    fitness = np.array([fitness_function(p[0], p[1]) for p in prey])
    
    # Find best solution (minimum for optimization)
    best_idx = np.argmin(fitness)
    best_position = prey[best_idx].copy()
    best_fitness = fitness[best_idx]
    
    # Create placeholders
    phase_placeholder = st.empty()
    chart_placeholder = st.empty()
    stats_placeholder = st.empty()
    progress_placeholder = st.empty()
    
    # Fitness history for convergence plot
    fitness_history = [best_fitness]
    
    for iteration in range(1, max_iterations + 1):
        # Get current phase
        phase, phase_title, phase_color, phase_desc = get_phase_info(iteration, max_iterations)
        
        # Display phase indicator
        phase_placeholder.markdown(
            f'<div class="phase-box {phase_color}">{phase_title}<br><small>{phase_desc}</small></div>',
            unsafe_allow_html=True
        )
        
        # Calculate velocity coefficient
        CF = (1 - iteration / max_iterations)**(2 * iteration / max_iterations)
        
        # Update prey positions based on phase
        for i in range(population_size):
            R = np.random.rand()
            
            if phase == 1:
                # Phase 1: Exploration - Brownian motion
                step_size = brownian_motion(2)
                RB = np.random.randn(2)
                prey[i] = prey[i] + 0.5 * R * RB * (best_position - RB * prey[i])
                
            elif phase == 2:
                # Phase 2: Transition - Mixed strategies
                if i < population_size // 2:
                    # First half: Lévy flight influence
                    RL = levy_flight(2)
                    prey[i] = best_position + 0.5 * CF * RL * (best_position - prey[i])
                else:
                    # Second half: Brownian motion influence
                    RB = np.random.randn(2)
                    prey[i] = prey[i] + 0.5 * CF * RB * (RB * best_position - prey[i])
                    
            else:
                # Phase 3: Exploitation - Lévy flight
                RL = levy_flight(2)
                prey[i] = best_position + 0.5 * CF * RL * (RL * best_position - prey[i])
            
            # FADs effect
            if np.random.rand() < fads_prob:
                if np.random.rand() < 0.5:
                    r1, r2 = np.random.randint(0, population_size, 2)
                    prey[i] = prey[i] + CF * (prey[r1] - prey[r2])
                else:
                    # Random position within bounds
                    prey[i] = np.array([
                        np.random.uniform(bounds[0], bounds[1]),
                        np.random.uniform(bounds[2], bounds[3])
                    ])
            
            # Boundary handling
            prey[i, 0] = np.clip(prey[i, 0], bounds[0], bounds[1])
            prey[i, 1] = np.clip(prey[i, 1], bounds[2], bounds[3])
        
        # Evaluate fitness
        fitness = np.array([fitness_function(p[0], p[1]) for p in prey])
        
        # Update best solution
        current_best_idx = np.argmin(fitness)
        if fitness[current_best_idx] < best_fitness:
            best_position = prey[current_best_idx].copy()
            best_fitness = fitness[current_best_idx]
        
        fitness_history.append(best_fitness)
        
        # Update visualization
        fig = create_ocean_plot(prey, best_position, best_fitness, iteration, max_iterations, bounds)
        chart_placeholder.plotly_chart(fig, use_container_width=True, key=f"chart_{iteration}")
        
        # Update statistics
        stats_placeholder.markdown(f"""
        <div class="stats-box">
            <h3>📊 Current Statistics</h3>
            <p><strong>🦈 Best Position:</strong> ({best_position[0]:.6f}, {best_position[1]:.6f})</p>
            <p><strong>🎯 Best Fitness:</strong> {best_fitness:.8f}</p>
            <p><strong>📈 Average Fitness:</strong> {np.mean(fitness):.6f}</p>
            <p><strong>🔄 Iteration:</strong> {iteration} / {max_iterations}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Progress bar
        progress_placeholder.progress(iteration / max_iterations)
        
        # Animation delay
        time.sleep(animation_speed / 1000)
    
    # Final results
    st.success("🎉 Optimization Complete!")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🏆 Final Results")
        st.markdown(f"""
        - **Best Position:** ({best_position[0]:.8f}, {best_position[1]:.8f})
        - **Best Fitness:** {best_fitness:.10f}
        - **Total Iterations:** {max_iterations}
        - **Population Size:** {population_size}
        """)
    
    with col2:
        # Convergence plot
        st.markdown("### 📉 Convergence History")
        conv_fig = go.Figure()
        conv_fig.add_trace(go.Scatter(
            x=list(range(len(fitness_history))),
            y=fitness_history,
            mode='lines',
            name='Best Fitness',
            line=dict(color='#0077be', width=2)
        ))
        conv_fig.update_layout(
            xaxis_title="Iteration",
            yaxis_title="Best Fitness",
            plot_bgcolor='rgba(173,216,230,0.3)',
            paper_bgcolor='rgba(224,247,250,0.5)',
            height=300
        )
        st.plotly_chart(conv_fig, use_container_width=True)
    
    return best_position, best_fitness


# Main application
st.markdown("---")

# Function preview
st.markdown("### 📐 Current Fitness Function")
st.code(f"f(x, y) = {custom_function}", language="python")

# Test the function
try:
    test_val = fitness_function(0, 0)
    st.success(f"✅ Function valid! f(0, 0) = {test_val:.6f}")
except Exception as e:
    st.error(f"❌ Invalid function: {e}")

st.markdown("---")

# Start button
if st.button("🚀 Start Optimization", type="primary", use_container_width=True):
    run_mpa()
else:
    st.info("👆 Click the button above to start the Marine Predators Algorithm visualization!")
    
    # Show sample visualization
    st.markdown("### 🎬 Preview")
    bounds = [x_min, x_max, y_min, y_max]
    sample_prey = initialize_population(population_size, bounds)
    sample_best = sample_prey[0]
    
    preview_fig = create_ocean_plot(sample_prey, sample_best, 0, 0, max_iterations, bounds)
    st.plotly_chart(preview_fig, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #0077be;">
    <p>🌊 <strong>Marine Predators Algorithm (MPA)</strong> Visualization 🦈</p>
    <p><em>Inspired by the foraging behavior of marine predators in the ocean</em></p>
</div>
""", unsafe_allow_html=True)
