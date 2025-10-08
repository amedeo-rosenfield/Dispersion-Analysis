"""
Rocket Dispersion Analysis Flask Web Application

A web-based version of the rocket dispersion analysis tool that runs in the browser.
Provides the same functionality as the desktop version but accessible via web interface.

Author: AI Assistant
Date: 2024
"""

from flask import Flask, render_template, request, jsonify, send_file
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for web
import matplotlib.pyplot as plt
import numpy as np
import io
import base64
from datetime import datetime
import os

app = Flask(__name__)

# Global variable to store last simulation results
last_results = None

def simulate_rocket_dispersion(mass, angle, thrust, wind_speed, num_simulations):
    """
    Rocket dispersion simulation function.
    
    This function simulates rocket trajectories with dispersion effects.
    Currently uses placeholder physics - replace with actual rocket physics.
    
    Args:
        mass (float): Rocket mass in kg
        angle (float): Launch angle in degrees
        thrust (float): Thrust in N
        wind_speed (float): Wind speed in m/s
        num_simulations (int): Number of simulation runs
        
    Returns:
        dict: Dictionary containing simulation results
    """
    # TODO: Implement actual rocket physics simulation here
    # This is a placeholder that generates random trajectory data
    
    np.random.seed(42)  # For reproducible results
    
    # Generate dummy trajectory data
    trajectories = []
    impact_points = []
    
    for i in range(num_simulations):
        # Simple ballistic trajectory with some randomness
        # This is NOT realistic rocket physics - just for demonstration
        
        # Add some randomness to parameters
        actual_angle = angle + np.random.normal(0, 2)  # ±2 degree variation
        actual_thrust = thrust + np.random.normal(0, thrust * 0.05)  # ±5% variation
        actual_wind = wind_speed + np.random.normal(0, 1)  # ±1 m/s variation
        
        # Simple trajectory calculation (placeholder physics)
        v0 = np.sqrt(actual_thrust / mass) * 10  # Dummy velocity calculation
        vx = v0 * np.cos(np.radians(actual_angle)) + actual_wind
        vy = v0 * np.sin(np.radians(actual_angle))
        
        # Time of flight (simplified)
        t_flight = 2 * vy / 9.81
        
        # Impact point
        impact_x = vx * t_flight
        impact_y = 0
        
        impact_points.append([impact_x, impact_y])
        
        # Generate trajectory points
        t = np.linspace(0, t_flight, 50)
        x = vx * t
        y = vy * t - 0.5 * 9.81 * t**2
        
        trajectories.append({'x': x.tolist(), 'y': y.tolist()})
    
    return {
        'trajectories': trajectories,
        'impact_points': impact_points,
        'parameters': {
            'mass': mass,
            'angle': angle,
            'thrust': thrust,
            'wind_speed': wind_speed,
            'num_simulations': num_simulations
        }
    }

def create_plot(results):
    """Create a matplotlib plot and return as base64 encoded image."""
    trajectories = results['trajectories']
    impact_points = np.array(results['impact_points'])
    
    # Create figure
    plt.figure(figsize=(10, 8))
    ax = plt.gca()
    
    # Plot trajectories
    for traj in trajectories:
        ax.plot(traj['x'], traj['y'], 'b-', alpha=0.3, linewidth=0.5)
    
    # Plot impact points
    ax.scatter(impact_points[:, 0], impact_points[:, 1], 
              c='red', s=10, alpha=0.6, label='Impact Points')
    
    # Calculate and plot statistics
    mean_x = np.mean(impact_points[:, 0])
    mean_y = np.mean(impact_points[:, 1])
    std_x = np.std(impact_points[:, 0])
    std_y = np.std(impact_points[:, 1])
    
    # Plot mean impact point
    ax.scatter(mean_x, mean_y, c='green', s=100, marker='x', 
              linewidth=3, label=f'Mean Impact ({mean_x:.1f}, {mean_y:.1f})')
    
    # Plot confidence ellipse (2-sigma)
    from matplotlib.patches import Ellipse
    ellipse = Ellipse((mean_x, mean_y), 4*std_x, 4*std_y, 
                     alpha=0.2, facecolor='yellow', edgecolor='orange')
    ax.add_patch(ellipse)
    
    ax.set_title("Rocket Trajectory Dispersion", fontsize=14, fontweight='bold')
    ax.set_xlabel("Horizontal Distance (m)")
    ax.set_ylabel("Vertical Distance (m)")
    ax.grid(True, alpha=0.3)
    ax.legend()
    
    # Set axis limits with some padding
    x_margin = max(50, 2 * std_x)
    y_margin = max(50, 2 * std_y)
    ax.set_xlim(max(0, mean_x - x_margin), mean_x + x_margin)
    ax.set_ylim(max(0, mean_y - y_margin), mean_y + y_margin)
    
    plt.tight_layout()
    
    # Convert plot to base64 string
    img_buffer = io.BytesIO()
    plt.savefig(img_buffer, format='png', dpi=150, bbox_inches='tight')
    img_buffer.seek(0)
    img_base64 = base64.b64encode(img_buffer.getvalue()).decode()
    plt.close()
    
    return img_base64

@app.route('/')
def index():
    """Main page route."""
    return render_template('index.html')

@app.route('/run_simulation', methods=['POST'])
def run_simulation():
    """API endpoint to run simulation."""
    try:
        # Get parameters from request
        data = request.get_json()
        
        mass = float(data.get('mass', 1.0))
        angle = float(data.get('angle', 45.0))
        thrust = float(data.get('thrust', 100.0))
        wind_speed = float(data.get('wind_speed', 5.0))
        num_simulations = int(data.get('num_simulations', 100))
        
        # Validate inputs
        if mass <= 0:
            return jsonify({'error': 'Rocket mass must be positive'}), 400
        if angle < 0 or angle > 90:
            return jsonify({'error': 'Launch angle must be between 0 and 90 degrees'}), 400
        if thrust <= 0:
            return jsonify({'error': 'Thrust must be positive'}), 400
        if num_simulations < 10:
            return jsonify({'error': 'Number of simulations must be at least 10'}), 400
        
        # Run simulation
        global last_results
        last_results = simulate_rocket_dispersion(mass, angle, thrust, wind_speed, num_simulations)
        
        # Create plot
        plot_base64 = create_plot(last_results)
        
        # Calculate statistics
        impact_points = np.array(last_results['impact_points'])
        mean_x = np.mean(impact_points[:, 0])
        mean_y = np.mean(impact_points[:, 1])
        std_x = np.std(impact_points[:, 0])
        std_y = np.std(impact_points[:, 1])
        max_x = np.max(impact_points[:, 0])
        min_x = np.min(impact_points[:, 0])
        
        statistics = {
            'mean_x': round(mean_x, 2),
            'mean_y': round(mean_y, 2),
            'std_x': round(std_x, 2),
            'std_y': round(std_y, 2),
            'max_x': round(max_x, 2),
            'min_x': round(min_x, 2),
            'dispersion': round(max_x - min_x, 2)
        }
        
        return jsonify({
            'success': True,
            'plot': plot_base64,
            'statistics': statistics,
            'parameters': last_results['parameters']
        })
        
    except Exception as e:
        return jsonify({'error': f'Simulation error: {str(e)}'}), 500

@app.route('/download_data', methods=['GET'])
def download_data():
    """Download simulation data as CSV."""
    if last_results is None:
        return jsonify({'error': 'No simulation data available'}), 400
    
    # Create CSV content
    impact_points = np.array(last_results['impact_points'])
    csv_content = "x_position,y_position\n"
    for point in impact_points:
        csv_content += f"{point[0]},{point[1]}\n"
    
    # Create response
    output = io.StringIO()
    output.write(csv_content)
    output.seek(0)
    
    return send_file(
        io.BytesIO(output.getvalue().encode()),
        mimetype='text/csv',
        as_attachment=True,
        download_name=f'rocket_dispersion_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
    )

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    
    # Use PORT environment variable for deployment platforms
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
